#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
簡單自動掃描 - SickOs 滲透測試工具
自動掃描 192.168.56.0/24 網段，支援可配置範圍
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


def scan_host(ip: str, ports: list, timeout: float = 0.2) -> bool:
    """偵測主機是否在線"""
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
    """掃描主機的開放埠口"""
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
        description='簡單自動掃描 192.168.56.0/24 網段',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
範例:
  python simple_auto_scan.py
  python simple_auto_scan.py --range 50 150
        '''
    )
    parser.add_argument('--range', nargs=2, type=int, default=[100, 119],
                        metavar=('START', 'END'),
                        help='IP 最後一組範圍 (預設: 100 119)')
    parser.add_argument('-b', '--base', default='192.168.56',
                        help='IP 前綴 (預設: 192.168.56)')
    args = parser.parse_args()

    start_i, end_i = args.range[0], args.range[1]
    if not (0 <= start_i <= 255 and 0 <= end_i <= 255 and start_i <= end_i):
        print("錯誤: --range 必須在 0-255 之間且 START <= END")
        sys.exit(1)

    base_prefix = args.base

    print("=" * 50)
    print(f"自動掃描 {base_prefix}.{start_i}-{end_i}")
    print("=" * 50)
    print()

    found = []
    discover_ports = [80, 22]

    print("正在掃描，請稍候...")
    print()

    for i in range(start_i, end_i + 1):
        ip = f"{base_prefix}.{i}"
        if scan_host(ip, discover_ports):
            if ip not in found:
                found.append(ip)
                print(f"✓ 找到: {ip}")

    print()
    print("=" * 50)

    if found:
        print(f"成功! 找到 {len(found)} 個主機")
        print("=" * 50)
        print()

        detail_ports = [21, 22, 80, 443, 3128, 3306, 8080]

        for ip in found:
            print(f"目標 IP: {ip}")
            print()
            print("開放埠口:")
            open_ports = scan_ports(ip, detail_ports)
            for port in open_ports:
                print(f"  - {port}/tcp")
            print()
            print("下一步:")
            print(f"  瀏覽器存取: http://{ip}")
            print(f"  完整測試: python simple_manual_test.py {ip}")
            print()
    else:
        print("未找到目標")
        print("=" * 50)
        print()
        print("請嘗試:")
        print("  1. 確認 VM 正在執行")
        print("  2. 檢查網路為 Host-Only")
        print("  3. 使用手動輸入模式: python simple_manual_test.py <IP>")
        print("  4. 擴大範圍: python simple_auto_scan.py --range 1 254")
        print()


if __name__ == "__main__":
    main()
