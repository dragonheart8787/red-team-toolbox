#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
一鍵使用全部功能 - Python 選單（避免 CMD 中文解析問題）
"""
import os
import sys
import subprocess

if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except (AttributeError, OSError):
        pass

ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)
TOOLS = os.path.join(ROOT, "tools")


def tool_py(name: str) -> str:
    return os.path.join(TOOLS, name)


def run(cmd):
    """執行命令"""
    if isinstance(cmd, str):
        cmd = cmd.split()
    p = subprocess.run(cmd)
    return p.returncode


def menu():
    try:
        from scope_guard import get_scope_message
        scope_msg = get_scope_message()
    except ImportError:
        scope_msg = ""
    print()
    print("=" * 64)
    print("    合法授權環境下的攻防學習框架")
    print("    All-in-One Menu - Test & Use All Features")
    if scope_msg:
        print(f"    {scope_msg}")
    print("=" * 64)
    print()
    print(" 【測試】")
    print("   T - 執行完整功能測試、產生報告")
    print()
    print(" 【SickOs 掃描】")
    print("   1 - 快速開始：ARP、輸入 IP、完整測試")
    print("   2 - 純網路掃描 no_vm_scan")
    print("   3 - 自動掃描網段 simple_auto_scan")
    print("   4 - 手動完整測試、指定 IP")
    print()
    print(" 【Kali 工具】")
    print("   5 - Kali 狀態檢查")
    print("   6 - Nmap 掃描")
    print("   7 - Nikto Web 掃描")
    print("   8 - 自訂 Kali 工具")
    print("   9 - Kali 安裝指引 WSL")
    print("   L - 列出 Kali 可用工具")
    print()
    print(" 【CRTO AI 助手 - 偵察與報告】")
    print("   S - 網路掃描 scan")
    print("   W - Web 偵察：目錄爆破、子網域等")
    print("   O - OSINT：Whois、DNS、憑證")
    print("   C - CRTO 完整 CLI")
    print()
    print(" 【實驗室模式 - 需 scope mode=lab】")
    print("   P - Payload 生成")
    print()
    print(" 【報告】")
    print("   R - 生成學術 Word 報告")
    print()
    print(" 【其他 - 需 scope 授權】")
    print("   H - HTB 自動攻擊")
    print("   0 - 離開")
    print()
    try:
        c = input("請選擇: ").strip().upper()
        return c if c else ""
    except (EOFError, KeyboardInterrupt):
        return "0"


def main():
    while True:
        choice = menu()
        if not choice:
            continue

        if choice == "0":
            print("再見")
            break

        if choice == "T":
            print("\n[執行完整功能測試]\n")
            run(["python", "test_all_features.py", "--quick"])
            if os.path.isdir("功能測試報告"):
                try:
                    o = input("是否開啟報告資料夾 Y/N: ").strip().upper()
                    if o == "Y":
                        os.startfile("功能測試報告")
                except (EOFError, KeyboardInterrupt):
                    pass
            input("\n按 Enter 繼續...")
            continue

        if choice == "1":
            print("\n[快速開始]\n")
            bat = os.path.join(ROOT, "快速開始.bat")
            if os.path.isfile(bat):
                subprocess.call(["cmd", "/c", bat])
            else:
                print("找不到 快速開始.bat")
            input("\n按 Enter 繼續...")
            continue

        if choice == "2":
            print("\n[純網路掃描]\n")
            run(["python", tool_py("no_vm_scan.py")])
            input("\n按 Enter 繼續...")
            continue

        if choice == "3":
            print("\n[自動掃描]\n")
            run(["python", tool_py("simple_auto_scan.py")])
            input("\n按 Enter 繼續...")
            continue

        if choice == "4":
            print("\n[手動完整測試]\n")
            try:
                ip = input("輸入目標 IP 例如 192.168.56.101: ").strip()
            except (EOFError, KeyboardInterrupt):
                continue
            if not ip:
                print("未輸入 IP")
            else:
                run(["python", tool_py("simple_manual_test.py"), ip])
            input("\n按 Enter 繼續...")
            continue

        if choice == "5":
            print("\n[Kali 狀態]\n")
            run(["python", tool_py("kali_orchestrator.py"), "status"])
            input("\n按 Enter 繼續...")
            continue

        if choice == "6":
            print("\n[Nmap 掃描]\n")
            try:
                target = input("輸入目標 IP: ").strip() or "192.168.56.101"
            except (EOFError, KeyboardInterrupt):
                continue
            run(["python", tool_py("kali_orchestrator.py"), "run", "nmap", "-sV", "-sC", target])
            input("\n按 Enter 繼續...")
            continue

        if choice == "7":
            print("\n[Nikto Web 掃描]\n")
            try:
                target = input("輸入目標 URL 例如 http://192.168.56.101: ").strip() or "http://192.168.56.101"
            except (EOFError, KeyboardInterrupt):
                continue
            run(["python", tool_py("kali_orchestrator.py"), "run", "nikto", "-h", target])
            input("\n按 Enter 繼續...")
            continue

        if choice == "8":
            print("\n[自訂 Kali 工具]\n")
            print("範例: nmap -sV 192.168.56.101")
            print("範例: gobuster dir -u http://192.168.56.101 -w /usr/share/wordlists/dirb/common.txt")
            print()
            try:
                tool = input("工具名稱: ").strip()
                args = input("參數: ").strip()
            except (EOFError, KeyboardInterrupt):
                continue
            if tool:
                run(["python", tool_py("kali_orchestrator.py"), "run", tool] + (args.split() if args else []))
            input("\n按 Enter 繼續...")
            continue

        if choice == "9":
            print("\n[Kali 安裝指引]\n")
            run(["python", tool_py("kali_orchestrator.py"), "install-wsl"])
            input("\n按 Enter 繼續...")
            continue

        if choice == "L":
            print("\n[列出 Kali 工具]\n")
            run(["python", tool_py("kali_orchestrator.py"), "list"])
            input("\n按 Enter 繼續...")
            continue

        if choice == "S":
            print("\n[CRTO 網路掃描]\n")
            try:
                target = input("輸入目標 IP/網域/CIDR: ").strip()
            except (EOFError, KeyboardInterrupt):
                continue
            if not target:
                print("未輸入目標")
            else:
                run(["python", "crto_ai_assistant.py", "scan", target])
            input("\n按 Enter 繼續...")
            continue

        if choice == "W":
            print("\n[CRTO Web 偵察]\n")
            print("子命令: enum-dirs, enum-subs, find-admin, extract-info, detect-shells")
            print("範例: web enum-dirs http://192.168.56.101")
            print()
            try:
                webcmd = input("子命令 如 enum-dirs: ").strip() or "enum-dirs"
                webarg = input("參數 URL 或網域: ").strip() or "http://192.168.56.101"
            except (EOFError, KeyboardInterrupt):
                continue
            run(["python", "crto_ai_assistant.py", "web", webcmd, webarg])
            input("\n按 Enter 繼續...")
            continue

        if choice == "O":
            print("\n[CRTO OSINT]\n")
            print("子命令: whois, dns, cert")
            print()
            try:
                ocmd = input("子命令 whois/dns/cert: ").strip() or "whois"
                oarg = input("網域: ").strip() or "example.com"
            except (EOFError, KeyboardInterrupt):
                continue
            run(["python", "crto_ai_assistant.py", "osint", ocmd, oarg])
            input("\n按 Enter 繼續...")
            continue

        if choice == "P":
            print("\n[CRTO Payload 生成]\n")
            try:
                lhost = input("LHOST 你的 IP: ").strip() or "192.168.56.1"
                lport = input("LPORT 埠口: ").strip() or "4444"
            except (EOFError, KeyboardInterrupt):
                continue
            run(["python", "crto_ai_assistant.py", "payload", "gen-revshell", "--lhost", lhost, "--lport", lport])
            input("\n按 Enter 繼續...")
            continue

        if choice == "C":
            print("\n[CRTO 完整 CLI]\n")
            print("輸入 CRTO 命令，例如 scan 192.168.56.101")
            print("輸入 help 查看所有命令")
            print("輸入 exit 返回主選單")
            print()
            while True:
                try:
                    cmd = input("CRTO> ").strip()
                except (EOFError, KeyboardInterrupt):
                    break
                if not cmd:
                    continue
                if cmd.upper() == "EXIT":
                    break
                if cmd.upper() == "HELP":
                    run(["python", "crto_ai_assistant.py", "--help"])
                else:
                    run(["python", "crto_ai_assistant.py"] + cmd.split())
            continue

        if choice == "R":
            print("\n[生成學術報告]\n")
            cmd_path = os.path.join(ROOT, "install_and_generate.cmd")
            if os.path.isfile(cmd_path):
                subprocess.call(["cmd", "/c", cmd_path])
            else:
                print("找不到 install_and_generate.cmd")
            input("\n按 Enter 繼續...")
            continue

        if choice == "H":
            print("\n[HTB 自動攻擊]\n")
            htb_candidates = [
                os.path.join(ROOT, "lab_only", "standalone", "🎯HTB自動攻擊啟動器.bat"),
                os.path.join(ROOT, "launchers", "🎯HTB自動攻擊啟動器.bat"),
            ]
            for p in htb_candidates:
                if os.path.isfile(p):
                    subprocess.call(["cmd", "/c", p])
                    break
            else:
                print("找不到 HTB 啟動器（預期於 lab_only/standalone/）")
            input("\n按 Enter 繼續...")
            continue

        print("無效選項，請重新選擇")


if __name__ == "__main__":
    main()
