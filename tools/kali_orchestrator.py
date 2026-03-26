#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kali Linux 工具編排器 - 內建 Kali 環境整合
Kali Linux Tool Orchestrator - Built-in Kali Integration

支援三種執行模式（優先順序）：
1. WSL2 Kali - 最佳（與主機共享網路，掃描 192.168.56.x 無問題）
2. Docker Kali - 內建容器（需 Docker Desktop）
3. 本機工具 - 若 nmap 等已安裝於 PATH

使用方式：
  python kali_orchestrator.py run nmap -sV -sC 192.168.56.101
  python kali_orchestrator.py run nikto -h http://192.168.56.101
  python kali_orchestrator.py install-wsl   # 安裝 WSL Kali
  python kali_orchestrator.py status       # 檢查環境狀態
"""

import subprocess
import sys
import os
import platform
import argparse
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Optional, List, Tuple, Dict, Any

# Windows 控制檯 UTF-8
if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except (AttributeError, OSError):
        pass

# 常用 Kali 工具清單（可透過 run 執行任意工具）
KALI_TOOLS = [
    "nmap", "nikto", "sqlmap", "gobuster", "dirb", "dirbuster",
    "hydra", "medusa", "metasploit-framework", "msfconsole",
    "whatweb", "wpscan", "joomscan", "uniscan",
    "aircrack-ng", "wireshark", "tcpdump",
    "searchsploit", "binwalk", "exiftool", "steghide",
    "hashcat", "john", "fcrackzip",
    "curl", "wget", "netcat", "nc", "ncat",
    "masscan", "zmap", "amass", "subfinder",
    "burpsuite", "zaproxy",
]


def _run_cmd(cmd: List[str], capture: bool = True, timeout: Optional[int] = 300) -> Tuple[int, str, str]:
    """執行命令，返回 (returncode, stdout, stderr)"""
    try:
        result = subprocess.run(
            cmd,
            capture_output=capture,
            text=True,
            timeout=timeout,
            encoding='utf-8',
            errors='replace'
        )
        out = result.stdout or ""
        err = result.stderr or ""
        return result.returncode, out, err
    except subprocess.TimeoutExpired:
        return -1, "", "命令執行超時"
    except FileNotFoundError:
        return -1, "", f"找不到命令: {cmd[0]}"
    except Exception as e:
        return -1, "", str(e)


def is_wsl_kali_available() -> bool:
    """檢查 WSL2 是否已安裝 Kali"""
    if platform.system() != 'Windows':
        return False
    code, out, _ = _run_cmd(["wsl", "-l", "-v"], timeout=10)
    if code != 0:
        return False
    # 檢查是否有 kali 或 Kali
    return 'kali' in out.lower()


def is_docker_available() -> bool:
    """檢查 Docker 是否可用"""
    code, _, _ = _run_cmd(["docker", "info"], timeout=5)
    return code == 0


def get_kali_container_name() -> str:
    """Kali 容器名稱"""
    return "sickos_kali_tools"


def is_kali_container_running() -> bool:
    """檢查 Kali 容器是否在運行"""
    code, out, _ = _run_cmd([
        "docker", "ps", "--filter", f"name={get_kali_container_name()}",
        "--format", "{{.Names}}"
    ], timeout=5)
    if code != 0:
        return False
    return get_kali_container_name() in (out or "").strip()


def ensure_kali_container() -> bool:
    """
    確保 Kali 容器存在並運行。
    使用官方 kalilinux/kali-rolling，首次運行時安裝常用工具。
    """
    name = get_kali_container_name()
    
    # 檢查是否已運行
    if is_kali_container_running():
        return True
    
    # 檢查是否有已停止的容器
    code, out, _ = _run_cmd([
        "docker", "ps", "-a", "--filter", f"name={name}",
        "--format", "{{.Names}}"
    ], timeout=5)
    if code == 0 and name in (out or ""):
        # 啟動現有容器
        code2, _, err = _run_cmd(["docker", "start", name], timeout=30)
        return code2 == 0
    
    # 建立新容器
    # 使用官方映像，掛載當前目錄便於存取結果
    work_dir = Path.cwd()
    cmd = [
        "docker", "run", "-d",
        "--name", name,
        "-v", f"{work_dir}:/workspace",
        "-w", "/workspace",
        "kalilinux/kali-rolling",
        "sleep", "infinity"
    ]
    code, _, err = _run_cmd(cmd, timeout=120)
    if code != 0:
        print(f"[!] 建立 Kali 容器失敗: {err}")
        return False
    
    # 首次啟動：安裝常用工具（非互動式）
    print("[*] 首次啟動，正在安裝常用 Kali 工具（約 3-5 分鐘）...")
    install_cmd = (
        "apt-get update -qq && "
        "DEBIAN_FRONTEND=noninteractive apt-get install -y -qq "
        "nmap nikto sqlmap gobuster dirb hydra whatweb curl wget netcat-openbsd "
        "2>/dev/null || true"
    )
    code2, out2, err2 = _run_cmd([
        "docker", "exec", name, "bash", "-c", install_cmd
    ], timeout=600)
    if code2 != 0:
        print("[!] 工具安裝可能未完成，但容器已就緒。可手動執行: docker exec -it", name, "apt install nmap nikto")
    else:
        print("[+] Kali 工具安裝完成")
    
    return True


def run_via_wsl_kali(tool: str, args: List[str], cwd: Optional[Path] = None) -> Tuple[int, str, str]:
    """透過 WSL Kali 執行工具"""
    # WSL 發行版名稱可能是 kali-linux 或 Kali
    distros = ["kali-linux", "Kali", "kali"]
    for distro in distros:
        cmd = ["wsl", "-d", distro, "-e", tool] + args
        code, out, err = _run_cmd(cmd, capture=False, timeout=600)
        if code != -1 or "not found" not in err.lower():
            return code, out, err
    return -1, "", "無法找到 WSL Kali 發行版"


def run_via_docker(tool: str, args: List[str], cwd: Optional[Path] = None) -> Tuple[int, str, str]:
    """透過 Docker Kali 容器執行工具"""
    if not ensure_kali_container():
        return -1, "", "Kali 容器無法啟動"
    
    name = get_kali_container_name()
    cmd = ["docker", "exec", "-i", name, tool] + args
    return _run_cmd(cmd, capture=False, timeout=600)


def parse_nmap_xml(xml_path: Path) -> Dict[str, Any]:
    """解析 Nmap XML 輸出，返回與 NetworkScanner 相同的結構"""
    try:
        tree = ET.parse(xml_path)
        root = tree.getroot()
        results = {'hosts': []}
        for host in root.findall('host'):
            addr_el = host.find('address')
            hostname_el = host.find('hostnames/hostname')
            status_el = host.find('status')
            if addr_el is None or status_el is None:
                continue
            host_info = {
                'address': addr_el.get('addr'),
                'hostname': hostname_el.get('name') if hostname_el is not None else '',
                'state': status_el.get('state'),
                'ports': []
            }
            for port in host.findall('ports/port'):
                service = port.find('service')
                port_info = {
                    'protocol': port.get('protocol'),
                    'port_id': port.get('portid'),
                    'state': port.find('state').get('state') if port.find('state') is not None else '',
                    'service': service.get('name') if service is not None else 'unknown',
                    'product': service.get('product') if service is not None else '',
                    'version': service.get('version') if service is not None else '',
                    'extrainfo': service.get('extrainfo') if service is not None else ''
                }
                if port_info['version'] and port_info['product']:
                    port_info['version'] = f"{port_info['product']} {port_info['version']}"
                host_info['ports'].append(port_info)
            results['hosts'].append(host_info)
        return results
    except Exception:
        return {'hosts': []}


def run_nmap(target: str, nmap_args: str = "-sV -sC", output_dir: Optional[Path] = None) -> Optional[Path]:
    """
    執行 nmap 掃描，優先使用 Kali 環境。返回 XML 輸出路徑供解析。
    供 NetworkScanner 或其他模組作為 fallback 使用。
    """
    from datetime import datetime
    out_dir = output_dir or Path("artifacts/scans")
    out_dir.mkdir(parents=True, exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe = target.replace("/", "_").replace(":", "_")
    xml_name = f"nmap_{safe}_{ts}.xml"
    xml_path = out_dir / xml_name
    # 容器內使用相對路徑 (workspace 掛載點)
    xml_in_container = f"artifacts/scans/{xml_name}"
    args = nmap_args.split() + [target, "-oX", xml_in_container]
    code = run_kali_tool("nmap", args, "auto")
    return xml_path if code == 0 and xml_path.exists() else None


def scan_with_kali_fallback(target: str, nmap_options: str = "-sV -sC", nmap_timing: str = "T4") -> Dict[str, Any]:
    """
    使用 Kali 環境執行 nmap 掃描並返回結構化結果。
    當本機無 nmap 時，供 crto_ai_assistant 等模組作為 fallback。
    """
    args_str = f"{nmap_options} -{nmap_timing}"
    xml_path = run_nmap(target, args_str)
    if xml_path:
        return parse_nmap_xml(xml_path)
    return {'hosts': []}


def run_kali_tool(tool: str, args: List[str], prefer: str = "auto") -> int:
    """
    執行 Kali 工具，自動選擇最佳環境。
    
    :param tool: 工具名稱 (如 nmap, nikto)
    :param args: 工具參數
    :param prefer: "wsl" | "docker" | "auto"
    :return: 工具返回碼
    """
    if prefer == "wsl" or (prefer == "auto" and is_wsl_kali_available()):
        code, _, _ = run_via_wsl_kali(tool, args)
        if code != -1:
            return code
    
    if prefer == "docker" or (prefer == "auto" and is_docker_available()):
        code, _, _ = run_via_docker(tool, args)
        if code != -1:
            return code
    
    # 嘗試本機 PATH
    if prefer == "auto":
        try:
            result = subprocess.run([tool] + args, timeout=600)
            return result.returncode
        except FileNotFoundError:
            pass
    
    print("[!] 無法執行工具。請安裝 Kali 環境：")
    print("    python kali_orchestrator.py install-wsl   # 推薦：WSL2 Kali")
    print("    或確保 Docker Desktop 已啟動")
    return -1


def install_wsl_kali() -> bool:
    """引導用戶安裝 WSL Kali"""
    if platform.system() != 'Windows':
        print("[!] 僅支援 Windows。Linux 用戶請直接使用系統的 Kali 或 apt install。")
        return False
    
    if is_wsl_kali_available():
        print("[+] WSL Kali 已安裝")
        return True
    
    print("=" * 60)
    print("  安裝 WSL2 Kali Linux")
    print("=" * 60)
    print()
    print("請以【管理員身份】開啟 PowerShell，執行：")
    print()
    print("  wsl --install -d kali-linux")
    print()
    print("安裝完成後重新啟動電腦，再執行本程式。")
    print()
    print("或從 Microsoft Store 搜尋「Kali Linux」安裝。")
    print("=" * 60)
    
    # 嘗試自動執行（需管理員權限）
    try:
        import ctypes
        if ctypes.windll.shell32.IsUserAnAdmin():
            print("\n[*] 偵測到管理員權限，嘗試安裝...")
            code, out, err = _run_cmd(["wsl", "--install", "-d", "kali-linux"], timeout=300)
            if code == 0:
                print("[+] 安裝已啟動，請依提示完成並重啟電腦")
                return True
    except Exception:
        pass
    
    return False


def print_status():
    """列印環境狀態"""
    print("\n" + "=" * 60)
    print("  Kali 工具環境狀態")
    print("=" * 60)
    
    wsl = is_wsl_kali_available()
    docker = is_docker_available()
    container = is_kali_container_running() if docker else False
    
    print(f"\n  WSL2 Kali:    {'✅ 已安裝' if wsl else '❌ 未安裝'}")
    print(f"  Docker:       {'✅ 可用' if docker else '❌ 不可用'}")
    print(f"  Kali 容器:    {'✅ 運行中' if container else '❌ 未運行' if docker else '-'}")
    
    if wsl:
        print("\n  推薦使用 WSL Kali（與主機共享網路，掃描本機 VM 無問題）")
    elif docker:
        print("\n  可使用 Docker Kali。執行任意工具時會自動啟動容器。")
    else:
        print("\n  請安裝 WSL Kali 或 Docker Desktop 以使用完整 Kali 工具鏈。")
    
    print("\n  常用工具: nmap, nikto, sqlmap, gobuster, hydra, dirb, whatweb ...")
    print("  執行範例: python kali_orchestrator.py run nmap -sV 192.168.56.101")
    print("=" * 60 + "\n")


def main():
    parser = argparse.ArgumentParser(
        description="Kali Linux 工具編排器 - 內建 Kali 環境",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
範例:
  python kali_orchestrator.py status
  python kali_orchestrator.py run nmap -sV -sC 192.168.56.101
  python kali_orchestrator.py run nikto -h http://192.168.56.101
  python kali_orchestrator.py run gobuster dir -u http://192.168.56.101 -w /usr/share/wordlists/dirb/common.txt
  python kali_orchestrator.py install-wsl
  python kali_orchestrator.py list
        """
    )
    sub = parser.add_subparsers(dest="cmd", help="子命令")
    
    # status
    sub.add_parser("status", help="檢查 Kali 環境狀態")
    
    # run
    p_run = sub.add_parser("run", help="執行 Kali 工具")
    p_run.add_argument("tool", help="工具名稱 (如 nmap, nikto)")
    p_run.add_argument("args", nargs=argparse.REMAINDER, help="工具參數")
    p_run.add_argument("--prefer", choices=["auto", "wsl", "docker"], default="auto",
                      help="優先使用的環境")
    
    # install-wsl
    sub.add_parser("install-wsl", help="安裝 WSL2 Kali Linux 指引")
    
    # list
    sub.add_parser("list", help="列出常用 Kali 工具")
    
    args = parser.parse_args()
    
    if args.cmd == "status":
        print_status()
        return 0
    
    if args.cmd == "run":
        tool = args.tool
        tool_args = args.args or []
        return run_kali_tool(tool, tool_args, args.prefer)
    
    if args.cmd == "install-wsl":
        install_wsl_kali()
        return 0
    
    if args.cmd == "list":
        print("\n常用 Kali 工具：\n")
        for t in sorted(KALI_TOOLS):
            print(f"  • {t}")
        print("\n執行: python kali_orchestrator.py run <工具> [參數]")
        print()
        return 0
    
    parser.print_help()
    return 0


if __name__ == "__main__":
    code = main()
    sys.exit(1 if code == -1 else code)
