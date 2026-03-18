#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
完全自动化测试工具 - Full Auto Test Tool
"""

import os
import sys
import socket
import subprocess
from datetime import datetime
import json

class AutoTester:
    def __init__(self):
        self.target_ip = None
        self.scan_results = {}
        self.vulnerabilities = []
    
    def print_banner(self):
        print("\n" + "="*60)
        print("SickOs 1.2 Full Auto Test Tool")
        print("="*60 + "\n")
    
    def check_vm_running(self):
        print("[Step 1/6] Checking VM status...")
        
        vbox_paths = [
            r"C:\Program Files\Oracle\VirtualBox\VBoxManage.exe",
            r"C:\Program Files (x86)\Oracle\VirtualBox\VBoxManage.exe"
        ]
        
        for vbox_path in vbox_paths:
            if os.path.exists(vbox_path):
                try:
                    result = subprocess.run(
                        [vbox_path, "list", "runningvms"],
                        capture_output=True,
                        text=True,
                        timeout=10
                    )
                    if "SickOs" in result.stdout or "sick" in result.stdout.lower():
                        print("  OK: VM is running\n")
                        return True
                except:
                    pass
        
        print("  WARNING: VM not running or not found\n")
        return False
    
    def scan_network(self):
        print("[Step 2/6] Scanning Host-Only network...")
        
        network = "192.168.56"
        found_hosts = []
        
        print(f"  Scanning {network}.0/24...")
        
        for i in range(1, 255):
            ip = f"{network}.{i}"
            
            # 快速扫描22和80端口
            for port in [22, 80]:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(0.1)
                result = sock.connect_ex((ip, port))
                sock.close()
                
                if result == 0:
                    if ip not in found_hosts and i not in [1, 2]:
                        found_hosts.append(ip)
                        print(f"  FOUND: {ip}")
                    break
        
        if found_hosts:
            self.target_ip = found_hosts[0]
            print(f"\n  Target IP: {self.target_ip}\n")
            return True
        else:
            print("\n  ERROR: No target found\n")
            return False
    
    def port_scan(self):
        print("[Step 3/6] Port scanning...")
        
        common_ports = [21, 22, 23, 25, 80, 443, 445, 3128, 3306, 8080]
        open_ports = []
        
        for port in common_ports:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)
            result = sock.connect_ex((self.target_ip, port))
            sock.close()
            
            if result == 0:
                open_ports.append(port)
                services = {21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP",
                           80: "HTTP", 443: "HTTPS", 445: "SMB", 3128: "Proxy",
                           3306: "MySQL", 8080: "HTTP-Alt"}
                service = services.get(port, "Unknown")
                print(f"  Port {port}/tcp OPEN - {service}")
        
        self.scan_results["open_ports"] = open_ports
        print(f"\n  Found {len(open_ports)} open ports\n")
        return len(open_ports) > 0
    
    def web_scan(self):
        if 80 not in self.scan_results.get("open_ports", []):
            return
        
        print("[Step 4/6] Web vulnerability scanning...")
        
        try:
            import requests
            url = f"http://{self.target_ip}"
            
            tests = [
                ("Directory Traversal", f"{url}/../../../etc/passwd"),
                ("Backup Files", f"{url}/backup.sql"),
                ("Config Files", f"{url}/config.php"),
                ("Admin Panel", f"{url}/admin"),
                ("PHPInfo", f"{url}/phpinfo.php"),
                ("Robots.txt", f"{url}/robots.txt"),
            ]
            
            for test_name, test_url in tests:
                try:
                    response = requests.get(test_url, timeout=3)
                    if response.status_code == 200:
                        print(f"  FOUND: {test_name} - {test_url}")
                        self.vulnerabilities.append({
                            "type": test_name,
                            "url": test_url,
                            "status": response.status_code
                        })
                except:
                    pass
            
            print(f"\n  Found {len(self.vulnerabilities)} potential vulnerabilities\n")
            
        except ImportError:
            print("  SKIPPED: requests module not installed")
            print("  Install: pip install requests\n")
    
    def ssh_test(self):
        if 22 not in self.scan_results.get("open_ports", []):
            return
        
        print("[Step 5/6] SSH weak password testing...")
        
        weak_passwords = [
            ("root", "root"),
            ("admin", "admin"),
            ("root", "toor"),
        ]
        
        try:
            import paramiko
            
            for username, password in weak_passwords:
                try:
                    ssh = paramiko.SSHClient()
                    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
                    ssh.connect(
                        self.target_ip,
                        port=22,
                        username=username,
                        password=password,
                        timeout=3,
                        allow_agent=False,
                        look_for_keys=False
                    )
                    
                    print(f"  CRITICAL: Weak password found - {username}:{password}")
                    self.vulnerabilities.append({
                        "type": "Weak SSH Credential",
                        "username": username,
                        "password": password,
                        "severity": "CRITICAL"
                    })
                    
                    ssh.close()
                    break
                except:
                    pass
            
            print()
            
        except ImportError:
            print("  SKIPPED: paramiko module not installed")
            print("  Install: pip install paramiko\n")
    
    def generate_report(self):
        print("[Step 6/6] Generating report...")
        
        report = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "target": "SickOs 1.2",
            "target_ip": self.target_ip,
            "status": "completed",
            "scan_results": self.scan_results,
            "vulnerabilities": self.vulnerabilities
        }
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_file = f"sickos_test_report_{timestamp}.json"
        
        with open(report_file, "w", encoding="utf-8") as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
        
        print(f"  Report saved: {report_file}\n")
        
        # 显示摘要
        print("="*60)
        print("TEST COMPLETE - Summary")
        print("="*60)
        print(f"\nTarget IP: {self.target_ip}")
        print(f"Open Ports: {len(self.scan_results.get('open_ports', []))}")
        print(f"Vulnerabilities: {len(self.vulnerabilities)}")
        print(f"\nReport: {report_file}")
        
        if self.vulnerabilities:
            print("\nFound Vulnerabilities:")
            for vuln in self.vulnerabilities:
                vuln_type = vuln.get("type", "Unknown")
                print(f"  - {vuln_type}")
        
        print("\nNext steps:")
        print(f"  1. Review the JSON report")
        print(f"  2. Visit: http://{self.target_ip}")
        print(f"  3. Use Metasploit for exploitation")
        print()
    
    def run(self):
        self.print_banner()
        
        try:
            if not self.check_vm_running():
                print("Please start the VM first\n")
                return False
            
            if not self.scan_network():
                return False
            
            if not self.port_scan():
                print("No open ports found\n")
                return False
            
            self.web_scan()
            self.ssh_test()
            self.generate_report()
            
            return True
            
        except KeyboardInterrupt:
            print("\n\nTest interrupted by user\n")
            return False
        except Exception as e:
            print(f"\nERROR: {e}\n")
            return False


def main():
    tester = AutoTester()
    tester.run()
    input("\nPress Enter to exit...")


if __name__ == "__main__":
    main()

