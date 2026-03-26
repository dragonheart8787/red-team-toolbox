#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess
import socket
import os
import sys

print("=" * 60)
print("🔍 虛擬机檢測工具")
print("=" * 60)
print()

# 1. 检查VirtualBox
print("[1/4] 检查 VirtualBox...")
vbox_paths = [
    r"C:\Program Files\Oracle\VirtualBox\VBoxManage.exe",
    r"C:\Program Files (x86)\Oracle\VirtualBox\VBoxManage.exe"
]

vbox_found = None
for path in vbox_paths:
    if os.path.exists(path):
        vbox_found = path
        print(f"✅ 找到: {path}")
        break

if not vbox_found:
    print("❌ VirtualBox 未找到")
    sys.exit(1)

print()

# 2. 检查運行中的虛擬机
print("[2/4] 检查運行中的虛擬机...")
try:
    result = subprocess.run(
        [vbox_found, "list", "runningvms"],
        capture_output=True,
        text=True,
        timeout=10
    )
    
    if result.stdout.strip():
        print("✅ 運行中的虛擬机:")
        for line in result.stdout.strip().split('\n'):
            print(f"   {line}")
    else:
        print("⚠️  没有運行中的虛擬机")
        print()
        print("💡 请先啟動虛擬机：")
        print("   1. 打开 VirtualBox")
        print("   2. 选择 SickOs1.2")
        print("   3. 点击 '啟動'")
        sys.exit(1)
except Exception as e:
    print(f"❌ 錯誤: {e}")
    sys.exit(1)

print()

# 3. 掃描網路
print("[3/4] 掃描 Host-Only 網路...")
network = "192.168.56"
found_hosts = []

print(f"正在掃描 {network}.0/24 ...")
for i in range(1, 255):
    ip = f"{network}.{i}"
    
    # 快速檢測
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.1)
    
    # 尝试連接常见端口
    for port in [22, 80]:
        result = sock.connect_ex((ip, port))
        if result == 0:
            if ip not in found_hosts:
                found_hosts.append(ip)
                print(f"✅ 發現主机: {ip}")
            break
    
    sock.close()

print()

if not found_hosts:
    print("❌ 未發現任何主机")
    print()
    print("💡 可能的原因：")
    print("   1. VM網路未配置为 Host-Only")
    print("   2. VM防火墙阻止連接")
    print("   3. VM还在啟動中（等待30秒后重试）")
    print()
    print("解决方法：")
    print("   1. 在VirtualBox中：設置 → 網路 → Host-Only Adapter")
    print("   2. 确保VM已完全啟動")
    print("   3. 重新運行此腳本")
    sys.exit(1)

# 4. 測試連接
print("[4/4] 測試連接...")
for target_ip in found_hosts:
    print(f"\n🎯 目標: {target_ip}")
    
    # 掃描端口
    common_ports = [21, 22, 23, 80, 443, 445, 3128, 3306, 8080]
    open_ports = []
    
    for port in common_ports:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((target_ip, port))
        sock.close()
        
        if result == 0:
            open_ports.append(port)
            service = {21: "FTP", 22: "SSH", 23: "Telnet", 80: "HTTP", 
                      443: "HTTPS", 445: "SMB", 3128: "Proxy", 
                      3306: "MySQL", 8080: "HTTP-Alt"}.get(port, "Unknown")
            print(f"   ✅ 端口 {port}/tcp - {service}")
    
    if open_ports:
        print()
        print("=" * 60)
        print("🎉 檢測成功！")
        print("=" * 60)
        print()
        print(f"目標IP: {target_ip}")
        print(f"开放端口: {', '.join(map(str, open_ports))}")
        print()
        print("下一步:")
        print(f"  1. 運行: python 🤖完全自動測試.py")
        print(f"  2. 或訪問: http://{target_ip}")
        print(f"  3. 或SSH: ssh user@{target_ip}")
        print()
        sys.exit(0)

print()
print("⚠️  未完全檢測到目標")
sys.exit(1)

