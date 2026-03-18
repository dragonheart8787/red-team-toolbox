#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🤖 SickOs 1.2 完全自动化测试工具
自动获取IP → 自动扫描 → 自动攻击 → 生成报告
"""

import os
import sys
import time
import json
import socket
import subprocess
from datetime import datetime
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn

console = Console()

class AutoTester:
    def __init__(self):
        self.target_ip = None
        self.scan_results = {}
        self.vulnerabilities = []
        self.report = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "target": "SickOs 1.2",
            "status": "started"
        }
    
    def print_banner(self):
        """显示横幅"""
        console.print("\n" + "="*60, style="cyan")
        console.print("🤖 SickOs 1.2 完全自动化测试工具".center(60), style="bold green")
        console.print("="*60 + "\n", style="cyan")
    
    def check_vm_running(self):
        """检查虚拟机是否运行"""
        console.print("[bold cyan]🔍 第1步: 检查虚拟机状态...[/bold cyan]")
        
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
                        console.print("   ✅ 虚拟机正在运行\n", style="green")
                        return True
                except:
                    pass
        
        console.print("   ⚠️  虚拟机未运行或未找到", style="yellow")
        console.print("   💡 请先运行: ⚡最简单导入.bat\n", style="cyan")
        return False
    
    def scan_network(self):
        """扫描网络获取目标IP"""
        console.print("[bold cyan]🔍 第2步: 扫描Host-Only网络...[/bold cyan]")
        
        # 扫描Host-Only网络段
        network = "192.168.56"
        found_hosts = []
        
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console
        ) as progress:
            task = progress.add_task("   正在扫描 192.168.56.0/24...", total=None)
            
            # 快速ping扫描
            for i in range(1, 255):
                ip = f"{network}.{i}"
                try:
                    # Windows ping命令
                    result = subprocess.run(
                        ["ping", "-n", "1", "-w", "100", ip],
                        capture_output=True,
                        timeout=1
                    )
                    if result.returncode == 0:
                        # 排除网关和本机
                        if i not in [1, 2]:
                            found_hosts.append(ip)
                            console.print(f"   ✅ 发现主机: {ip}", style="green")
                except:
                    continue
        
        if found_hosts:
            self.target_ip = found_hosts[0]
            console.print(f"\n   🎯 目标IP: {self.target_ip}\n", style="bold green")
            self.report["target_ip"] = self.target_ip
            return True
        else:
            console.print("\n   ❌ 未发现目标主机", style="red")
            console.print("   💡 请确保虚拟机正在运行并配置为Host-Only网络\n", style="cyan")
            return False
    
    def port_scan(self):
        """端口扫描"""
        console.print("[bold cyan]🔍 第3步: 端口扫描...[/bold cyan]")
        
        common_ports = [21, 22, 23, 25, 80, 443, 445, 3306, 3389, 8080, 8443]
        open_ports = []
        
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console
        ) as progress:
            task = progress.add_task(f"   正在扫描 {self.target_ip}...", total=len(common_ports))
            
            for port in common_ports:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(1)
                result = sock.connect_ex((self.target_ip, port))
                sock.close()
                
                if result == 0:
                    open_ports.append(port)
                    service = self.guess_service(port)
                    console.print(f"   ✅ 端口 {port}/tcp 开放 - {service}", style="green")
                
                progress.advance(task)
        
        self.scan_results["open_ports"] = open_ports
        console.print(f"\n   📊 发现 {len(open_ports)} 个开放端口\n", style="bold cyan")
        return len(open_ports) > 0
    
    def guess_service(self, port):
        """猜测服务类型"""
        services = {
            21: "FTP",
            22: "SSH",
            23: "Telnet",
            25: "SMTP",
            80: "HTTP",
            443: "HTTPS",
            445: "SMB",
            3306: "MySQL",
            3389: "RDP",
            8080: "HTTP-Proxy",
            8443: "HTTPS-Alt"
        }
        return services.get(port, "Unknown")
    
    def web_vulnerability_scan(self):
        """Web漏洞扫描"""
        if 80 not in self.scan_results.get("open_ports", []):
            return
        
        console.print("[bold cyan]🔍 第4步: Web漏洞扫描...[/bold cyan]")
        
        try:
            import requests
            url = f"http://{self.target_ip}"
            
            # 基础检测
            tests = [
                ("目录遍历", f"{url}/../../../etc/passwd"),
                ("备份文件", f"{url}/backup.sql"),
                ("配置文件", f"{url}/config.php"),
                ("管理面板", f"{url}/admin"),
                ("phpinfo", f"{url}/phpinfo.php"),
                ("robots.txt", f"{url}/robots.txt"),
            ]
            
            for test_name, test_url in tests:
                try:
                    response = requests.get(test_url, timeout=3)
                    if response.status_code == 200:
                        console.print(f"   ⚠️  {test_name}: {test_url}", style="yellow")
                        self.vulnerabilities.append({
                            "type": test_name,
                            "url": test_url,
                            "status": response.status_code
                        })
                    elif response.status_code == 403:
                        console.print(f"   ℹ️  {test_name}: 存在但禁止访问", style="blue")
                except:
                    pass
            
            # SQL注入快速检测
            sql_tests = [
                f"{url}/?id=1'",
                f"{url}/?id=1 OR 1=1--",
                f"{url}/?id=1 AND 1=2",
            ]
            
            for sql_url in sql_tests:
                try:
                    response = requests.get(sql_url, timeout=3)
                    if "sql" in response.text.lower() or "mysql" in response.text.lower():
                        console.print(f"   🚨 可能存在SQL注入: {sql_url}", style="red")
                        self.vulnerabilities.append({
                            "type": "SQL Injection",
                            "url": sql_url,
                            "severity": "HIGH"
                        })
                        break
                except:
                    pass
            
            console.print(f"\n   📊 发现 {len(self.vulnerabilities)} 个潜在漏洞\n", style="bold cyan")
            
        except ImportError:
            console.print("   ⚠️  requests模块未安装，跳过Web扫描", style="yellow")
            console.print("   💡 运行: pip install requests\n", style="cyan")
    
    def ssh_weak_password_test(self):
        """SSH弱密码测试"""
        if 22 not in self.scan_results.get("open_ports", []):
            return
        
        console.print("[bold cyan]🔍 第5步: SSH弱密码测试...[/bold cyan]")
        
        weak_passwords = [
            ("root", "root"),
            ("admin", "admin"),
            ("root", "toor"),
            ("root", "password"),
            ("john", "password"),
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
                    
                    console.print(f"   🚨 发现弱密码: {username}:{password}", style="red bold")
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
            
        except ImportError:
            console.print("   ⚠️  paramiko模块未安装，跳过SSH测试", style="yellow")
            console.print("   💡 运行: pip install paramiko\n", style="cyan")
    
    def generate_report(self):
        """生成测试报告"""
        console.print("[bold cyan]📝 第6步: 生成测试报告...[/bold cyan]")
        
        self.report["status"] = "completed"
        self.report["scan_results"] = self.scan_results
        self.report["vulnerabilities"] = self.vulnerabilities
        
        # 保存JSON报告
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_file = f"sickos_auto_test_report_{timestamp}.json"
        
        with open(report_file, "w", encoding="utf-8") as f:
            json.dump(self.report, f, indent=2, ensure_ascii=False)
        
        console.print(f"   ✅ 报告已保存: {report_file}\n", style="green")
        
        # 显示摘要
        self.display_summary()
    
    def display_summary(self):
        """显示测试摘要"""
        table = Table(title="🎯 测试摘要", show_header=True, header_style="bold cyan")
        table.add_column("项目", style="cyan")
        table.add_column("结果", style="green")
        
        table.add_row("目标IP", self.target_ip or "未获取")
        table.add_row("开放端口", str(len(self.scan_results.get("open_ports", []))))
        table.add_row("发现漏洞", str(len(self.vulnerabilities)))
        table.add_row("测试时间", self.report["timestamp"])
        
        console.print(table)
        console.print()
        
        if self.vulnerabilities:
            vuln_table = Table(title="⚠️  发现的漏洞", show_header=True, header_style="bold red")
            vuln_table.add_column("类型", style="yellow")
            vuln_table.add_column("详情", style="white")
            
            for vuln in self.vulnerabilities:
                vuln_type = vuln.get("type", "Unknown")
                details = vuln.get("url") or vuln.get("username", "")
                vuln_table.add_row(vuln_type, str(details))
            
            console.print(vuln_table)
            console.print()
    
    def run(self):
        """运行完整测试流程"""
        self.print_banner()
        
        try:
            # 步骤1: 检查VM
            if not self.check_vm_running():
                console.print("[yellow]⚠️  请先启动虚拟机，然后重新运行此脚本[/yellow]\n")
                return False
            
            # 步骤2: 获取IP
            if not self.scan_network():
                return False
            
            # 步骤3: 端口扫描
            if not self.port_scan():
                console.print("[yellow]⚠️  未发现开放端口[/yellow]\n")
                return False
            
            # 步骤4: Web扫描
            self.web_vulnerability_scan()
            
            # 步骤5: SSH测试
            self.ssh_weak_password_test()
            
            # 步骤6: 生成报告
            self.generate_report()
            
            # 成功
            console.print(Panel.fit(
                "[bold green]✅ 自动化测试完成！[/bold green]\n\n"
                f"🎯 目标: {self.target_ip}\n"
                f"📊 开放端口: {len(self.scan_results.get('open_ports', []))}\n"
                f"⚠️  发现漏洞: {len(self.vulnerabilities)}\n\n"
                "[cyan]下一步:[/cyan]\n"
                "1. 查看详细报告JSON文件\n"
                "2. 使用专业工具深入测试\n"
                "3. 尝试漏洞利用",
                title="🎉 测试完成",
                border_style="green"
            ))
            
            return True
            
        except KeyboardInterrupt:
            console.print("\n\n[yellow]⚠️  用户中断测试[/yellow]\n")
            return False
        except Exception as e:
            console.print(f"\n[red]❌ 错误: {e}[/red]\n")
            return False


def main():
    """主函数"""
    tester = AutoTester()
    success = tester.run()
    
    if success:
        console.print("\n[bold cyan]💡 提示:[/bold cyan]")
        console.print("   • 使用Metasploit进行深入利用")
        console.print("   • 尝试发现的弱密码")
        console.print("   • 探索Web应用漏洞")
        console.print("   • 查找权限提升路径\n")
    
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()

