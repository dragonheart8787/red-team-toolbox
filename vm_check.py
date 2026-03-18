#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""虚拟机检测工具 - VM Detection Tool"""

import subprocess
import socket
import os
import sys

print("\n" + "="*60)
print("VM Detection Tool - 虚拟机检测")
print("="*60 + "\n")

# 检查VirtualBox
print("[1/3] Checking VirtualBox...")
vbox_paths = [
    r"C:\Program Files\Oracle\VirtualBox\VBoxManage.exe",
    r"C:\Program Files (x86)\Oracle\VirtualBox\VBoxManage.exe"
]

vbox = None
for p in vbox_paths:
    if os.path.exists(p):
        vbox = p
        print(f"  OK: Found at {p}\n")
        break

if not vbox:
    print("  ERROR: VirtualBox not found\n")
    input("Press Enter to exit...")
    sys.exit(1)

# 检查VM
print("[2/3] Checking running VMs...")
try:
    r = subprocess.run([vbox, "list", "runningvms"], 
                      capture_output=True, text=True, timeout=5)
    if r.stdout.strip():
        print("  OK: Running VMs found:")
        for line in r.stdout.strip().split('\n'):
            print(f"     {line}")
        print()
    else:
        print("  WARNING: No running VMs detected")
        print("  Please start SickOs1.2 in VirtualBox first\n")
        input("Press Enter to exit...")
        sys.exit(1)
except Exception as e:
    print(f"  ERROR: {e}\n")
    input("Press Enter to exit...")
    sys.exit(1)

# 扫描网络
print("[3/3] Scanning network 192.168.56.0/24...")
print("  This may take 10-20 seconds...")
found = []

for i in range(1, 255):
    ip = f"192.168.56.{i}"
    
    # 尝试连接常见端口
    for port in [22, 80]:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.1)
        try:
            if s.connect_ex((ip, port)) == 0:
                if ip not in found:
                    found.append(ip)
                    print(f"  FOUND: {ip}")
                break
        except:
            pass
        finally:
            s.close()

print()

if found:
    print("="*60)
    print("SUCCESS - Detection Complete")
    print("="*60 + "\n")
    
    for ip in found:
        print(f"Target IP: {ip}")
        
        # 扫描端口
        ports = [21, 22, 23, 80, 443, 445, 3128, 3306, 8080]
        open_ports = []
        
        print("Scanning ports...")
        for port in ports:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(1)
            if s.connect_ex((ip, port)) == 0:
                open_ports.append(port)
                services = {21: "FTP", 22: "SSH", 23: "Telnet", 80: "HTTP", 
                           443: "HTTPS", 445: "SMB", 3128: "Proxy", 
                           3306: "MySQL", 8080: "HTTP-Alt"}
                print(f"  - Port {port}/tcp OPEN - {services.get(port, 'Unknown')}")
            s.close()
        
        if open_ports:
            print(f"\nOpen ports: {', '.join(map(str, open_ports))}")
            print("\nNext steps:")
            print(f"  1. Browser: http://{ip}")
            print(f"  2. SSH: ssh user@{ip}")
            print(f"  3. Auto test: python vm_auto_test.py")
            print()
        
        sys.exit(0)
else:
    print("="*60)
    print("ERROR - No target found")
    print("="*60 + "\n")
    print("Possible reasons:")
    print("  1. VM network is not set to Host-Only")
    print("  2. VM is still booting (wait 30-60 seconds)")
    print("  3. Firewall is blocking")
    print("\nSolution:")
    print("  VirtualBox -> SickOs1.2 -> Settings -> Network")
    print("  -> Adapter 1 -> Host-Only Adapter\n")
    print("  Then restart VM and run this script again\n")

input("\nPress Enter to exit...")
sys.exit(1)

