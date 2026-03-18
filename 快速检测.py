#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""快速检测虚拟机和网络"""

import subprocess
import socket
import os

print("\n" + "="*60)
print("🔍 快速检测")
print("="*60 + "\n")

# 检查VirtualBox
print("[1/3] 检查 VirtualBox...")
vbox_paths = [
    r"C:\Program Files\Oracle\VirtualBox\VBoxManage.exe",
    r"C:\Program Files (x86)\Oracle\VirtualBox\VBoxManage.exe"
]

vbox = None
for p in vbox_paths:
    if os.path.exists(p):
        vbox = p
        print(f"  ✅ {p}\n")
        break

if not vbox:
    print("  ❌ VirtualBox 未安装\n")
    input("按回车键退出...")
    exit(1)

# 检查VM
print("[2/3] 检查虚拟机状态...")
try:
    r = subprocess.run([vbox, "list", "runningvms"], 
                      capture_output=True, text=True, timeout=5)
    if r.stdout.strip():
        print("  ✅ 运行中:")
        for line in r.stdout.strip().split('\n'):
            print(f"     {line}")
        print()
    else:
        print("  ⚠️  没有运行中的VM")
        print("  💡 请先在VirtualBox中启动 SickOs1.2\n")
        input("按回车键退出...")
        exit(1)
except Exception as e:
    print(f"  ❌ 错误: {e}\n")
    input("按回车键退出...")
    exit(1)

# 扫描网络
print("[3/3] 扫描网络 192.168.56.0/24...")
found = []

for i in range(1, 255):
    ip = f"192.168.56.{i}"
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.05)
    
    try:
        if s.connect_ex((ip, 22)) == 0 or s.connect_ex((ip, 80)) == 0:
            found.append(ip)
            print(f"  ✅ 发现: {ip}")
    except:
        pass
    finally:
        s.close()

print()

if found:
    print("="*60)
    print("🎉 检测成功！")
    print("="*60 + "\n")
    
    for ip in found:
        print(f"🎯 目标IP: {ip}")
        
        # 扫描端口
        ports = [21, 22, 80, 443, 3128, 3306, 8080]
        open_ports = []
        
        for port in ports:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.5)
            if s.connect_ex((ip, port)) == 0:
                open_ports.append(port)
            s.close()
        
        if open_ports:
            print(f"📊 开放端口: {', '.join(map(str, open_ports))}")
            print()
            print("下一步:")
            print(f"  • 浏览器访问: http://{ip}")
            print(f"  • 自动测试: python 🤖完全自动测试.py")
            print()
else:
    print("❌ 未发现目标\n")
    print("可能原因:")
    print("  1. VM网络未设为 Host-Only")
    print("  2. VM还在启动中（等待30秒后重试）")
    print("  3. 防火墙阻止\n")
    print("解决:")
    print("  VirtualBox → SickOs1.2 → 设置 → 网络 → Host-Only Adapter\n")

input("\n按回车键退出...")

