#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
純網路掃描 - 不檢查虛擬機器
Pure Network Scan - No VM Check

支援可配置網段、完整錯誤處理、資源自動釋放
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
import argparse
import re


def validate_ip(ip: str) -> bool:
    """驗證 IPv4 位址格式"""
    pattern = r'^(\d{1,3}\.){3}\d{1,3}$'
    if not re.match(pattern, ip):
        return False
    return all(0 <= int(octet) <= 255 for octet in ip.split('.'))


def parse_network(network: str) -> tuple:
    """
    解析網段，返回 (base_prefix, start, end)
    例如: 192.168.56.0/24 -> ("192.168.56", 0, 255)
         192.168.56.100-120 -> ("192.168.56", 100, 120)
    """
    if '/' in network:
        base, cidr = network.rsplit('/', 1)
        if not validate_ip(base):
            return None
        base_prefix = base.rsplit('.', 1)[0]
        try:
            prefix_len = int(cidr)
            if prefix_len == 24:
                return (base_prefix, 0, 255)
            elif prefix_len == 16:
                return (base_prefix, 0, 255)  # 簡化處理
        except ValueError:
            return None
    elif '-' in network:
        try:
            start_ip, end_part = network.rsplit('.', 1)
            start_last, end_last = end_part.split('-')
            start_last, end_last = int(start_last), int(end_last)
            if 0 <= start_last <= 255 and 0 <= end_last <= 255 and start_last <= end_last:
                return (start_ip, start_last, end_last)
        except (ValueError, AttributeError):
            pass
    return None


def scan_host(ip: str, ports: list, timeout: float = 0.15) -> bool:
    """偵測主機是否在線（任一埠開放即視為在線）"""
    for port in ports:
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.settimeout(timeout)
                if s.connect_ex((ip, port)) == 0:
                    return True
        except (socket.error, socket.timeout, OSError):
            continue
    return False


def scan_ports(ip: str, ports: list, timeout: float = 1.0) -> list:
    """掃描主機的開放埠"""
    open_ports = []
    for port in ports:
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.settimeout(timeout)
                if s.connect_ex((ip, port)) == 0:
                    open_ports.append(port)
        except (socket.error, socket.timeout, OSError):
            pass
    return open_ports


def main():
    parser = argparse.ArgumentParser(
        description='純網路掃描 - 不檢查虛擬機器，直接掃描網路',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
範例:
  python no_vm_scan.py
  python no_vm_scan.py -n 192.168.56.0/24
  python no_vm_scan.py -n 192.168.56.100-120
  python no_vm_scan.py --range 50 150
        '''
    )
    parser.add_argument('-n', '--network', default='192.168.56.100-119',
                        help='掃描網段 (預設: 192.168.56.100-119)')
    parser.add_argument('--range', nargs=2, type=int, metavar=('START', 'END'),
                        help='IP 最後一組範圍，如 --range 50 150')
    parser.add_argument('-t', '--timeout', type=float, default=0.15,
                        help='發現超時秒數 (預設: 0.15)')
    args = parser.parse_args()

    # 解析網段
    if args.range:
        start_o, end_o = args.range
        if not (0 <= start_o <= 255 and 0 <= end_o <= 255 and start_o <= end_o):
            print("錯誤: --range 必須在 0-255 之間且 START <= END")
            sys.exit(1)
        base_prefix = "192.168.56"
        start_i, end_i = start_o, end_o
    else:
        parsed = parse_network(args.network)
        if parsed is None:
            # 預設格式 192.168.56.100-119
            if '100-119' in args.network or args.network == '192.168.56.100-119':
                base_prefix, start_i, end_i = "192.168.56", 100, 119
            else:
                print(f"錯誤: 無法解析網段 '{args.network}'")
                print("支援格式: 192.168.56.0/24 或 192.168.56.100-119")
                sys.exit(1)
        else:
            base_prefix, start_i, end_i = parsed

    print("\n" + "=" * 60)
    print("純網路掃描 - Pure Network Scanner")
    print("不檢查虛擬機器軟體，直接掃描網路")
    print("=" * 60 + "\n")

    print(f"掃描 {base_prefix}.{start_i}-{end_i} ...")
    print("這可能需要 10-20 秒...\n")

    found = []
    discover_ports = [80, 22, 443, 3128]

    for i in range(start_i, end_i + 1):
        ip = f"{base_prefix}.{i}"
        if scan_host(ip, discover_ports, args.timeout):
            if ip not in found:
                found.append(ip)
                print(f"✓ 發現: {ip} (埠回應)")

    print()
    print("=" * 60)

    if found:
        print(f"成功! 找到 {len(found)} 個活動主機")
        print("=" * 60 + "\n")

        ports = [21, 22, 23, 80, 443, 445, 3128, 3306, 8080, 8443]
        services = {
            21: "FTP", 22: "SSH", 23: "Telnet", 80: "HTTP",
            443: "HTTPS", 445: "SMB", 3128: "Proxy",
            3306: "MySQL", 8080: "HTTP-Alt", 8443: "HTTPS-Alt"
        }

        for ip in found:
            print(f"目標: {ip}")
            print("\n掃描埠:")

            open_ports = scan_ports(ip, ports)
            for port in open_ports:
                print(f"  ✓ {port}/tcp - {services.get(port, 'Unknown')}")

            print(f"\n開放埠: {len(open_ports)}")
            if open_ports:
                print(f"埠列表: {', '.join(map(str, open_ports))}")

            print("\n下一步:")
            print(f"  • 瀏覽器: http://{ip}")
            print(f"  • 詳細測試: python simple_manual_test.py {ip}")
            print(f"  • 專業掃描: nmap -sV -sC {ip}")
            print()
    else:
        print("未找到活動主機")
        print("=" * 60 + "\n")
        print("可能原因:")
        print("  1. 目標不在指定網段")
        print("  2. 主機未啟動")
        print("  3. 防火牆阻擋")
        print("\n嘗試:")
        print("  1. 手動指定 IP: python simple_manual_test.py <IP>")
        print("  2. 使用 ARP: arp -a")
        print("  3. 檢查網路設定")
        print("  4. 擴大範圍: python no_vm_scan.py --range 1 254")
        print()

    if sys.stdin.isatty():
        input("按 Enter 鍵結束...")


if __name__ == "__main__":
    main()
