#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
簡單手動測試 - SickOs 滲透測試工具
支援參數解析、IP 驗證、完整錯誤處理
"""

# Windows 控制檯 UTF-8 支援
import sys
if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except (AttributeError, OSError):
        pass

import socket
import sys
import json
import re
import argparse
from datetime import datetime

# 抑制 requests 的 SSL 警告（滲透測試環境常用自簽憑證）
try:
    import urllib3
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
except ImportError:
    pass


def validate_ip(ip: str) -> bool:
    """驗證 IPv4 位址格式"""
    pattern = r'^(\d{1,3}\.){3}\d{1,3}$'
    if not re.match(pattern, ip):
        return False
    return all(0 <= int(octet) <= 255 for octet in ip.split('.'))


def scan_port(ip: str, port: int, timeout: float = 1.0) -> bool:
    """掃描單一埠，使用 context manager 確保資源釋放"""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            return s.connect_ex((ip, port)) == 0
    except (socket.error, socket.timeout, OSError):
        return False


def main():
    parser = argparse.ArgumentParser(
        description='SickOs 簡單手動測試工具',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
範例:
  python simple_manual_test.py 192.168.56.101
  python simple_manual_test.py 192.168.56.101 -o report.json
  python simple_manual_test.py 192.168.56.101 --no-web
        '''
    )
    parser.add_argument('target', help='目標 IP 位址')
    parser.add_argument('-o', '--output', help='報告輸出路徑（預設: test_report_<IP>.json）')
    parser.add_argument('--no-web', action='store_true', help='跳過 Web 服務測試')
    parser.add_argument('--no-ssh', action='store_true', help='跳過 SSH 弱密碼測試')
    parser.add_argument('-t', '--timeout', type=float, default=1.0, help='埠掃描超時秒數 (預設: 1.0)')
    args = parser.parse_args()

    target_ip = args.target.strip()

    if not validate_ip(target_ip):
        print(f"錯誤: 無效的 IP 位址 '{target_ip}'")
        print("範例: 192.168.56.101")
        sys.exit(1)

    print()
    print("=" * 50)
    print(f"測試目標: {target_ip}")
    print("=" * 50)
    print()

    # 測試連線
    print("[1/4] 測試連線...")
    try:
        if scan_port(target_ip, 80, timeout=2):
            print("  ✓ 目標可達")
        else:
            print("  ✗ 無法連接到 80 埠口")
            print("  嘗試其他埠口...")
    except Exception as e:
        print(f"  ✗ 連線失敗: {e}")

    print()

    # 埠掃描
    print("[2/4] 掃描埠...")
    open_ports = []
    ports_to_scan = [21, 22, 23, 80, 443, 445, 3128, 3306, 8080, 8443]
    services = {
        21: "FTP", 22: "SSH", 23: "Telnet", 80: "HTTP",
        443: "HTTPS", 445: "SMB", 3128: "Proxy",
        3306: "MySQL", 8080: "HTTP-Alt", 8443: "HTTPS-Alt"
    }

    for port in ports_to_scan:
        if scan_port(target_ip, port, args.timeout):
            open_ports.append(port)
            print(f"  ✓ {port}/tcp - {services.get(port, 'Unknown')}")

    print(f"\n  找到 {len(open_ports)} 個開放埠")
    print()

    # Web 測試
    if not args.no_web and (80 in open_ports or 443 in open_ports or 8080 in open_ports):
        print("[3/4] 測試 Web 服務...")

        try:
            import requests

            urls = []
            if 80 in open_ports:
                urls.append(f"http://{target_ip}")
            if 443 in open_ports:
                urls.append(f"https://{target_ip}")
            if 8080 in open_ports:
                urls.append(f"http://{target_ip}:8080")

            for url in urls:
                try:
                    r = requests.get(url, timeout=3, verify=False)
                    print(f"  ✓ {url} - 狀態碼: {r.status_code}")

                    test_paths = ["/robots.txt", "/admin", "/phpmyadmin"]
                    for path in test_paths:
                        try:
                            r2 = requests.get(url + path, timeout=2, verify=False)
                            if r2.status_code == 200:
                                print(f"    → {path} - 存在!")
                        except (requests.RequestException, requests.Timeout):
                            pass
                except (requests.RequestException, requests.Timeout) as e:
                    print(f"  ✗ {url} - 無法存取: {e}")

        except ImportError:
            print("  提示: 安裝 requests 可進行 Web 測試")
            print("  命令: pip install requests")
    else:
        reason = "已停用" if args.no_web else "沒有 Web 埠"
        print(f"[3/4] 跳過 Web 測試 ({reason})")

    print()

    # SSH 測試
    if not args.no_ssh and 22 in open_ports:
        print("[4/4] 測試 SSH...")

        try:
            import paramiko

            test_creds = [
                ("root", "root"),
                ("admin", "admin"),
                ("john", "password"),
            ]

            found_cred = False
            for username, password in test_creds:
                try:
                    ssh = paramiko.SSHClient()
                    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
                    ssh.connect(
                        target_ip,
                        port=22,
                        username=username,
                        password=password,
                        timeout=3,
                        allow_agent=False,
                        look_for_keys=False
                    )
                    print(f"  ✓ 弱密碼: {username}:{password}")
                    found_cred = True
                    ssh.close()
                    break
                except (paramiko.AuthenticationException, paramiko.SSHException, OSError):
                    pass

            if not found_cred:
                print("  - 未找到弱密碼")

        except ImportError:
            print("  提示: 安裝 paramiko 可進行 SSH 測試")
            print("  命令: pip install paramiko")
    else:
        reason = "已停用" if args.no_ssh else "SSH 埠未開放"
        print(f"[4/4] 跳過 SSH 測試 ({reason})")

    print()

    # 生成報告
    print("=" * 50)
    print("測試完成")
    print("=" * 50)
    print()
    print(f"目標 IP: {target_ip}")
    print(f"開放埠: {len(open_ports)}")
    if open_ports:
        print(f"埠列表: {', '.join(map(str, open_ports))}")
    print()

    report = {
        "target": target_ip,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "open_ports": open_ports,
        "status": "completed"
    }

    report_file = args.output or f"test_report_{target_ip.replace('.', '_')}.json"
    try:
        with open(report_file, "w", encoding="utf-8") as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
        print(f"報告已儲存: {report_file}")
    except OSError as e:
        print(f"警告: 無法儲存報告 - {e}")

    print()
    print("下一步:")
    if 80 in open_ports:
        print(f"  • 瀏覽器存取: http://{target_ip}")
    if 22 in open_ports:
        print(f"  • SSH 連線: ssh user@{target_ip}")
    print("  • 使用專業工具: nmap, metasploit")
    print()


if __name__ == "__main__":
    main()
