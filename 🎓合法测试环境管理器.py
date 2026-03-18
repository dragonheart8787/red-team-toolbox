#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🎓 合法测试环境管理器
提供专业、知名、免费的测试平台集成
"""

import os
import sys
import subprocess
import webbrowser
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.prompt import Prompt, Confirm
import requests
import json

console = Console()

class LegalTestEnvironmentManager:
    """合法测试环境管理器"""
    
    def __init__(self):
        self.console = Console()
        self.test_environments = self.load_test_environments()
        
    def load_test_environments(self):
        """加载所有测试环境"""
        return {
            # 在线测试平台
            'online': {
                'hackthebox': {
                    'name': 'HackTheBox',
                    'description': '最知名的CTF渗透测试平台',
                    'url': 'https://www.hackthebox.com',
                    'type': 'online',
                    'difficulty': '中等到高',
                    'free': '部分免费',
                    'vpn_required': True,
                    'features': ['真实环境', '社区支持', '排行榜', '认证考试']
                },
                'tryhackme': {
                    'name': 'TryHackMe',
                    'description': '友好的渗透测试学习平台',
                    'url': 'https://tryhackme.com',
                    'type': 'online',
                    'difficulty': '简单到中等',
                    'free': '大部分免费',
                    'vpn_required': True,
                    'features': ['学习路径', '实时靶机', '教程丰富', '初学者友好']
                },
                'overthewire': {
                    'name': 'OverTheWire',
                    'description': '经典的渗透测试练习平台',
                    'url': 'https://overthewire.org/wargames/',
                    'type': 'online',
                    'difficulty': '简单到高',
                    'free': '完全免费',
                    'vpn_required': False,
                    'features': ['SSH连接', '多种难度', '经典题目', '社区活跃']
                },
                'vulnhub': {
                    'name': 'VulnHub',
                    'description': '提供可下载的虚拟机靶场',
                    'url': 'https://www.vulnhub.com',
                    'type': 'download',
                    'difficulty': '简单到高',
                    'free': '完全免费',
                    'vpn_required': False,
                    'features': ['离线练习', '多种场景', 'VM镜像', '详细说明']
                },
                'picoctf': {
                    'name': 'picoCTF',
                    'description': 'CMU大学的CTF竞赛平台',
                    'url': 'https://picoctf.org',
                    'type': 'online',
                    'difficulty': '简单到中等',
                    'free': '完全免费',
                    'vpn_required': False,
                    'features': ['教育向', '初学者友好', '多类别挑战', '官方背景']
                },
                'ctftime': {
                    'name': 'CTFtime',
                    'description': 'CTF赛事信息平台',
                    'url': 'https://ctftime.org',
                    'type': 'online',
                    'difficulty': '变化',
                    'free': '完全免费',
                    'vpn_required': False,
                    'features': ['赛事日历', '团队排名', '题目归档', '全球赛事']
                }
            },
            
            # 本地测试环境
            'local': {
                'dvwa': {
                    'name': 'DVWA (Damn Vulnerable Web Application)',
                    'description': '最流行的Web漏洞练习平台',
                    'url': 'https://github.com/digininja/DVWA',
                    'type': 'docker/local',
                    'difficulty': '简单到中等',
                    'free': '完全免费',
                    'docker_image': 'vulnerables/web-dvwa',
                    'port': 80,
                    'features': ['SQL注入', 'XSS', 'CSRF', '文件上传', '命令注入']
                },
                'webgoat': {
                    'name': 'WebGoat',
                    'description': 'OWASP官方Web安全训练平台',
                    'url': 'https://github.com/WebGoat/WebGoat',
                    'type': 'docker/local',
                    'difficulty': '简单到中等',
                    'free': '完全免费',
                    'docker_image': 'webgoat/webgoat',
                    'port': 8080,
                    'features': ['OWASP Top 10', '交互式教程', '即时反馈', '进度跟踪']
                },
                'juice_shop': {
                    'name': 'OWASP Juice Shop',
                    'description': 'OWASP现代Web应用漏洞靶场',
                    'url': 'https://github.com/juice-shop/juice-shop',
                    'type': 'docker/local',
                    'difficulty': '简单到高',
                    'free': '完全免费',
                    'docker_image': 'bkimminich/juice-shop',
                    'port': 3000,
                    'features': ['现代框架', '复杂挑战', 'OWASP认证', 'CTF模式']
                },
                'mutillidae': {
                    'name': 'Mutillidae II',
                    'description': '免费开源的Web漏洞测试平台',
                    'url': 'https://github.com/webpwnized/mutillidae',
                    'type': 'docker/local',
                    'difficulty': '简单到中等',
                    'free': '完全免费',
                    'docker_image': 'citizenstig/nowasp',
                    'port': 80,
                    'features': ['多种漏洞', '视频教程', '提示系统', '易于部署']
                },
                'metasploitable2': {
                    'name': 'Metasploitable 2',
                    'description': '经典的Linux漏洞靶机',
                    'url': 'https://sourceforge.net/projects/metasploitable/',
                    'type': 'vm',
                    'difficulty': '简单到中等',
                    'free': '完全免费',
                    'features': ['多服务漏洞', 'Metasploit测试', '经典靶机', '社区资源']
                },
                'metasploitable3': {
                    'name': 'Metasploitable 3',
                    'description': 'Windows/Linux双版本漏洞靶机',
                    'url': 'https://github.com/rapid7/metasploitable3',
                    'type': 'vm',
                    'difficulty': '中等',
                    'free': '完全免费',
                    'features': ['现代系统', '多平台', '复杂环境', 'Rapid7官方']
                }
            },
            
            # GitHub测试场
            'github': {
                'security_lab': {
                    'name': 'GitHub Security Lab',
                    'description': 'GitHub官方安全研究实验室',
                    'url': 'https://securitylab.github.com',
                    'type': 'online',
                    'difficulty': '中等到高',
                    'free': '完全免费',
                    'features': ['代码安全', '漏洞研究', 'CTF挑战', '官方支持']
                },
                'vulnerable_repos': {
                    'name': '漏洞代码仓库集合',
                    'description': '专门用于测试的漏洞代码库',
                    'url': 'https://github.com/topics/vulnerable',
                    'type': 'download',
                    'difficulty': '变化',
                    'free': '完全免费',
                    'features': ['真实代码', '多种语言', '学习资源', '开源']
                }
            }
        }
    
    def show_main_menu(self):
        """显示主菜单"""
        while True:
            self.console.clear()
            self.console.print(Panel.fit(
                "[bold cyan]🎓 合法测试环境管理器[/bold cyan]\n"
                "[yellow]专业 • 知名 • 免费 • 合法[/yellow]",
                border_style="cyan"
            ))
            
            self.console.print("\n[cyan]请选择测试环境类型：[/cyan]")
            self.console.print("[yellow]1.[/yellow] 🌐 在线测试平台 (HTB、TryHackMe等)")
            self.console.print("[yellow]2.[/yellow] 🐳 本地Docker环境 (DVWA、WebGoat等)")
            self.console.print("[yellow]3.[/yellow] 💻 虚拟机靶场 (Metasploitable等)")
            self.console.print("[yellow]4.[/yellow] 🔧 GitHub测试场")
            self.console.print("[yellow]5.[/yellow] 🚀 快速启动推荐环境")
            self.console.print("[yellow]6.[/yellow] 📊 显示所有环境对比")
            self.console.print("[yellow]7.[/yellow] 🎯 配置HTB连接")
            self.console.print("[yellow]8.[/yellow] 🧪 测试当前环境")
            self.console.print("[yellow]0.[/yellow] ❌ 退出")
            
            choice = Prompt.ask("\n[yellow]请选择[/yellow]", default="1")
            
            if choice == '0':
                break
            elif choice == '1':
                self.show_online_platforms()
            elif choice == '2':
                self.show_docker_environments()
            elif choice == '3':
                self.show_vm_environments()
            elif choice == '4':
                self.show_github_resources()
            elif choice == '5':
                self.quick_start_recommended()
            elif choice == '6':
                self.show_environment_comparison()
            elif choice == '7':
                self.configure_htb_connection()
            elif choice == '8':
                self.test_environment()
            
            if choice != '0':
                input("\n按 Enter 继续...")
    
    def show_online_platforms(self):
        """显示在线测试平台"""
        self.console.print(Panel(
            "[bold green]🌐 在线测试平台[/bold green]",
            border_style="green"
        ))
        
        table = Table(title="推荐的在线渗透测试平台")
        table.add_column("平台", style="cyan")
        table.add_column("难度", style="yellow")
        table.add_column("费用", style="green")
        table.add_column("特点", style="magenta")
        
        for key, env in self.test_environments['online'].items():
            table.add_row(
                env['name'],
                env['difficulty'],
                env['free'],
                ', '.join(env['features'][:2])
            )
        
        self.console.print(table)
        
        # 让用户选择
        self.console.print("\n[cyan]选择一个平台查看详情：[/cyan]")
        choices = list(self.test_environments['online'].keys())
        for i, key in enumerate(choices, 1):
            self.console.print(f"[yellow]{i}.[/yellow] {self.test_environments['online'][key]['name']}")
        
        choice = Prompt.ask("\n[yellow]选择 (0返回)[/yellow]", default="0")
        
        if choice != '0' and choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(choices):
                self.show_platform_details(self.test_environments['online'][choices[idx]])
    
    def show_platform_details(self, env):
        """显示平台详细信息"""
        self.console.print(Panel(
            f"[bold cyan]{env['name']}[/bold cyan]\n\n"
            f"[yellow]描述:[/yellow] {env['description']}\n"
            f"[yellow]网址:[/yellow] {env['url']}\n"
            f"[yellow]类型:[/yellow] {env['type']}\n"
            f"[yellow]难度:[/yellow] {env['difficulty']}\n"
            f"[yellow]费用:[/yellow] {env['free']}\n"
            f"[yellow]需要VPN:[/yellow] {'是' if env.get('vpn_required') else '否'}\n\n"
            f"[green]特点:[/green]\n" + '\n'.join(f"  • {f}" for f in env['features']),
            border_style="cyan"
        ))
        
        # 提供操作选项
        self.console.print("\n[cyan]可用操作：[/cyan]")
        self.console.print("[yellow]1.[/yellow] 🌐 在浏览器中打开")
        self.console.print("[yellow]2.[/yellow] 🎯 使用HTB攻击工具测试此平台")
        self.console.print("[yellow]0.[/yellow] 返回")
        
        action = Prompt.ask("\n[yellow]选择操作[/yellow]", default="0")
        
        if action == '1':
            webbrowser.open(env['url'])
            self.console.print(f"[green]✅ 已在浏览器中打开 {env['name']}[/green]")
        elif action == '2':
            self.launch_htb_attack_for_platform(env)
    
    def show_docker_environments(self):
        """显示Docker环境"""
        self.console.print(Panel(
            "[bold green]🐳 本地Docker测试环境[/bold green]\n"
            "[yellow]这些环境可以在您的本地机器上运行[/yellow]",
            border_style="green"
        ))
        
        table = Table(title="推荐的Docker测试环境")
        table.add_column("环境", style="cyan")
        table.add_column("端口", style="yellow")
        table.add_column("难度", style="green")
        table.add_column("主要漏洞", style="magenta")
        
        for key, env in self.test_environments['local'].items():
            if env['type'] in ['docker/local', 'docker']:
                table.add_row(
                    env['name'],
                    str(env.get('port', 'N/A')),
                    env['difficulty'],
                    ', '.join(env['features'][:2])
                )
        
        self.console.print(table)
        
        # Docker操作菜单
        self.console.print("\n[cyan]Docker环境操作：[/cyan]")
        self.console.print("[yellow]1.[/yellow] 🚀 一键启动DVWA")
        self.console.print("[yellow]2.[/yellow] 🚀 一键启动WebGoat")
        self.console.print("[yellow]3.[/yellow] 🚀 一键启动Juice Shop")
        self.console.print("[yellow]4.[/yellow] 📋 查看Docker安装指南")
        self.console.print("[yellow]5.[/yellow] 🎯 测试本地环境")
        self.console.print("[yellow]0.[/yellow] 返回")
        
        action = Prompt.ask("\n[yellow]选择操作[/yellow]", default="0")
        
        if action == '1':
            self.quick_start_dvwa()
        elif action == '2':
            self.quick_start_webgoat()
        elif action == '3':
            self.quick_start_juice_shop()
        elif action == '4':
            self.show_docker_installation_guide()
        elif action == '5':
            self.test_local_environment()
    
    def quick_start_dvwa(self):
        """快速启动DVWA"""
        self.console.print(Panel(
            "[bold cyan]🚀 启动 DVWA[/bold cyan]\n"
            "[yellow]Damn Vulnerable Web Application[/yellow]",
            border_style="cyan"
        ))
        
        # 检查Docker
        if not self.check_docker_installed():
            self.console.print("[red]❌ 请先安装Docker[/red]")
            return
        
        self.console.print("[yellow]正在启动DVWA容器...[/yellow]")
        
        # Docker命令
        cmd = "docker run -d -p 80:80 vulnerables/web-dvwa"
        
        try:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            
            if result.returncode == 0:
                self.console.print("[green]✅ DVWA已成功启动！[/green]")
                self.console.print(f"\n[cyan]访问地址:[/cyan] http://localhost")
                self.console.print(f"[cyan]默认账号:[/cyan] admin / password")
                
                if Confirm.ask("\n是否在浏览器中打开?"):
                    webbrowser.open("http://localhost")
                
                if Confirm.ask("\n是否使用HTB工具攻击此环境?"):
                    self.launch_htb_attack_local("localhost", "80")
            else:
                self.console.print(f"[red]❌ 启动失败: {result.stderr}[/red]")
                
        except Exception as e:
            self.console.print(f"[red]❌ 错误: {e}[/red]")
    
    def quick_start_webgoat(self):
        """快速启动WebGoat"""
        self.console.print(Panel(
            "[bold cyan]🚀 启动 WebGoat[/bold cyan]\n"
            "[yellow]OWASP官方Web安全训练平台[/yellow]",
            border_style="cyan"
        ))
        
        if not self.check_docker_installed():
            self.console.print("[red]❌ 请先安装Docker[/red]")
            return
        
        self.console.print("[yellow]正在启动WebGoat容器...[/yellow]")
        
        cmd = "docker run -d -p 8080:8080 -p 9090:9090 webgoat/webgoat"
        
        try:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            
            if result.returncode == 0:
                self.console.print("[green]✅ WebGoat已成功启动！[/green]")
                self.console.print(f"\n[cyan]WebGoat地址:[/cyan] http://localhost:8080/WebGoat")
                self.console.print(f"[cyan]WebWolf地址:[/cyan] http://localhost:9090/WebWolf")
                
                if Confirm.ask("\n是否在浏览器中打开?"):
                    webbrowser.open("http://localhost:8080/WebGoat")
                
                if Confirm.ask("\n是否使用HTB工具攻击此环境?"):
                    self.launch_htb_attack_local("localhost", "8080")
            else:
                self.console.print(f"[red]❌ 启动失败: {result.stderr}[/red]")
                
        except Exception as e:
            self.console.print(f"[red]❌ 错误: {e}[/red]")
    
    def quick_start_juice_shop(self):
        """快速启动Juice Shop"""
        self.console.print(Panel(
            "[bold cyan]🚀 启动 OWASP Juice Shop[/bold cyan]\n"
            "[yellow]现代Web应用漏洞靶场[/yellow]",
            border_style="cyan"
        ))
        
        if not self.check_docker_installed():
            self.console.print("[red]❌ 请先安装Docker[/red]")
            return
        
        self.console.print("[yellow]正在启动Juice Shop容器...[/yellow]")
        
        cmd = "docker run -d -p 3000:3000 bkimminich/juice-shop"
        
        try:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            
            if result.returncode == 0:
                self.console.print("[green]✅ Juice Shop已成功启动！[/green]")
                self.console.print(f"\n[cyan]访问地址:[/cyan] http://localhost:3000")
                
                if Confirm.ask("\n是否在浏览器中打开?"):
                    webbrowser.open("http://localhost:3000")
                
                if Confirm.ask("\n是否使用HTB工具攻击此环境?"):
                    self.launch_htb_attack_local("localhost", "3000")
            else:
                self.console.print(f"[red]❌ 启动失败: {result.stderr}[/red]")
                
        except Exception as e:
            self.console.print(f"[red]❌ 错误: {e}[/red]")
    
    def check_docker_installed(self):
        """检查Docker是否安装"""
        try:
            result = subprocess.run("docker --version", shell=True, capture_output=True)
            return result.returncode == 0
        except:
            return False
    
    def show_docker_installation_guide(self):
        """显示Docker安装指南"""
        self.console.print(Panel(
            "[bold cyan]🐳 Docker 安装指南[/bold cyan]\n\n"
            "[yellow]Windows:[/yellow]\n"
            "1. 下载 Docker Desktop: https://www.docker.com/products/docker-desktop\n"
            "2. 双击安装程序\n"
            "3. 重启电脑\n"
            "4. 启动 Docker Desktop\n\n"
            "[yellow]Linux:[/yellow]\n"
            "curl -fsSL https://get.docker.com -o get-docker.sh\n"
            "sudo sh get-docker.sh\n"
            "sudo systemctl start docker\n\n"
            "[yellow]macOS:[/yellow]\n"
            "1. 下载 Docker Desktop for Mac\n"
            "2. 拖拽到应用程序文件夹\n"
            "3. 启动 Docker Desktop",
            border_style="cyan"
        ))
    
    def quick_start_recommended(self):
        """快速启动推荐环境"""
        self.console.print(Panel(
            "[bold green]🚀 快速启动推荐环境[/bold green]\n"
            "[yellow]为初学者推荐最适合的测试环境[/yellow]",
            border_style="green"
        ))
        
        self.console.print("\n[cyan]推荐方案：[/cyan]\n")
        self.console.print("[green]🥇 最推荐 - DVWA[/green]")
        self.console.print("   • 最简单易用")
        self.console.print("   • 漏洞类型全面")
        self.console.print("   • 社区资源丰富")
        self.console.print("   • 一键启动\n")
        
        self.console.print("[yellow]🥈 次推荐 - OWASP Juice Shop[/yellow]")
        self.console.print("   • 现代Web应用")
        self.console.print("   • 挑战有趣")
        self.console.print("   • 官方认证\n")
        
        self.console.print("[cyan]🥉 进阶 - HackTheBox[/cyan]")
        self.console.print("   • 真实环境")
        self.console.print("   • 社区活跃")
        self.console.print("   • 需要注册\n")
        
        choice = Prompt.ask(
            "[yellow]选择启动环境[/yellow]",
            choices=['1', '2', '3', '0'],
            default='1'
        )
        
        if choice == '1':
            self.quick_start_dvwa()
        elif choice == '2':
            self.quick_start_juice_shop()
        elif choice == '3':
            webbrowser.open("https://www.hackthebox.com")
            self.console.print("[green]✅ 已打开HackTheBox网站[/green]")
    
    def show_environment_comparison(self):
        """显示环境对比"""
        table = Table(title="🎯 测试环境全面对比")
        table.add_column("环境", style="cyan", width=20)
        table.add_column("类型", style="yellow", width=10)
        table.add_column("难度", style="green", width=10)
        table.add_column("费用", style="magenta", width=10)
        table.add_column("推荐度", style="red", width=10)
        
        recommendations = [
            ("DVWA", "本地", "简单", "免费", "⭐⭐⭐⭐⭐"),
            ("WebGoat", "本地", "简单", "免费", "⭐⭐⭐⭐⭐"),
            ("Juice Shop", "本地", "中等", "免费", "⭐⭐⭐⭐"),
            ("HackTheBox", "在线", "中高", "部分免费", "⭐⭐⭐⭐⭐"),
            ("TryHackMe", "在线", "简单", "大部分免费", "⭐⭐⭐⭐"),
            ("OverTheWire", "在线", "中等", "免费", "⭐⭐⭐⭐"),
            ("VulnHub", "VM", "变化", "免费", "⭐⭐⭐"),
        ]
        
        for env, type_, diff, cost, stars in recommendations:
            table.add_row(env, type_, diff, cost, stars)
        
        self.console.print(table)
    
    def configure_htb_connection(self):
        """配置HTB连接"""
        self.console.print(Panel(
            "[bold cyan]🎯 配置 HackTheBox 连接[/bold cyan]",
            border_style="cyan"
        ))
        
        self.console.print("\n[yellow]配置步骤：[/yellow]\n")
        self.console.print("1. 📝 注册HTB账号: https://www.hackthebox.com")
        self.console.print("2. 🔐 下载VPN配置文件")
        self.console.print("3. 🔌 连接OpenVPN\n")
        
        if Confirm.ask("是否已完成注册?"):
            if Confirm.ask("是否已下载VPN配置?"):
                self.console.print("\n[cyan]连接VPN命令：[/cyan]")
                self.console.print("[yellow]sudo openvpn your_vpn_config.ovpn[/yellow]")
                
                if Confirm.ask("\n已连接VPN?"):
                    # 测试连接
                    target = Prompt.ask("[yellow]输入HTB靶机IP[/yellow]")
                    if target:
                        self.console.print(f"\n[green]✅ 配置完成！可以攻击 {target}[/green]")
                        
                        if Confirm.ask("\n是否立即启动HTB攻击?"):
                            self.launch_htb_attack_local(target, "auto")
        else:
            if Confirm.ask("是否在浏览器中打开注册页面?"):
                webbrowser.open("https://www.hackthebox.com/register")
    
    def test_environment(self):
        """测试当前环境"""
        self.console.print(Panel(
            "[bold cyan]🧪 测试当前环境[/bold cyan]",
            border_style="cyan"
        ))
        
        self.console.print("\n[yellow]正在检测可用的测试目标...[/yellow]\n")
        
        # 测试本地环境
        local_targets = [
            ("localhost", 80, "DVWA"),
            ("localhost", 8080, "WebGoat"),
            ("localhost", 3000, "Juice Shop"),
            ("127.0.0.1", 80, "本地Web服务"),
        ]
        
        available = []
        
        for host, port, name in local_targets:
            if self.check_port_open(host, port):
                available.append((host, port, name))
                self.console.print(f"[green]✅ {name} ({host}:{port}) - 可用[/green]")
            else:
                self.console.print(f"[dim]⚪ {name} ({host}:{port}) - 未运行[/dim]")
        
        if available:
            self.console.print(f"\n[green]发现 {len(available)} 个可用目标[/green]")
            
            if Confirm.ask("\n是否攻击检测到的目标?"):
                choice = Prompt.ask(
                    "[yellow]选择目标序号[/yellow]",
                    choices=[str(i+1) for i in range(len(available))] + ['0'],
                    default='1'
                )
                
                if choice != '0':
                    idx = int(choice) - 1
                    host, port, name = available[idx]
                    self.launch_htb_attack_local(host, str(port))
        else:
            self.console.print("\n[yellow]⚠️ 未发现可用的测试目标[/yellow]")
            self.console.print("[cyan]建议: 使用 '快速启动推荐环境' 来启动测试靶场[/cyan]")
    
    def check_port_open(self, host, port):
        """检查端口是否开放"""
        import socket
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)
            result = sock.connect_ex((host, port))
            sock.close()
            return result == 0
        except:
            return False
    
    def launch_htb_attack_local(self, target, port):
        """启动HTB攻击工具"""
        self.console.print(f"\n[cyan]正在启动HTB自动攻击工具...[/cyan]")
        self.console.print(f"[yellow]目标: {target}:{port}[/yellow]\n")
        
        # 创建启动脚本
        script = f"""
import sys
sys.path.insert(0, '.')
from crto_red_team_assistant import HTBAutoAttacker

print("🎯 启动HTB自动攻击")
print(f"目标: {target}")
print(f"端口: {port}\\n")

attacker = HTBAutoAttacker("{target}", "1")
attacker.execute_full_attack_chain()
"""
        
        # 保存并执行
        with open("temp_attack.py", "w", encoding="utf-8") as f:
            f.write(script)
        
        self.console.print("[green]✅ 攻击脚本已生成[/green]")
        self.console.print("[yellow]执行命令: python temp_attack.py[/yellow]\n")
        
        if Confirm.ask("是否立即执行?"):
            try:
                subprocess.run([sys.executable, "temp_attack.py"])
            except Exception as e:
                self.console.print(f"[red]❌ 执行失败: {e}[/red]")
    
    def launch_htb_attack_for_platform(self, env):
        """为特定平台启动HTB攻击"""
        self.console.print(f"\n[yellow]⚠️ {env['name']} 是在线平台[/yellow]")
        self.console.print("[yellow]请先：[/yellow]")
        self.console.print("1. 注册账号")
        self.console.print("2. 启动靶机")
        self.console.print("3. 获取靶机IP")
        self.console.print("4. (如需要)连接VPN\n")
        
        if Confirm.ask("已完成准备工作?"):
            target = Prompt.ask("[yellow]输入目标IP[/yellow]")
            if target:
                self.launch_htb_attack_local(target, "auto")
    
    def test_local_environment(self):
        """测试本地环境"""
        self.test_environment()
    
    def show_vm_environments(self):
        """显示虚拟机环境"""
        self.console.print(Panel(
            "[bold green]💻 虚拟机测试环境[/bold green]\n"
            "[yellow]需要VirtualBox或VMware[/yellow]",
            border_style="green"
        ))
        
        table = Table(title="推荐的虚拟机靶场")
        table.add_column("名称", style="cyan")
        table.add_column("类型", style="yellow")
        table.add_column("下载", style="green")
        
        vm_envs = [
            ("Metasploitable 2", "Linux", "SourceForge"),
            ("Metasploitable 3", "Win/Linux", "GitHub"),
            ("VulnHub靶机", "多种", "VulnHub"),
        ]
        
        for name, type_, download in vm_envs:
            table.add_row(name, type_, download)
        
        self.console.print(table)
        
        self.console.print("\n[cyan]推荐下载地址：[/cyan]")
        self.console.print("• Metasploitable 2: https://sourceforge.net/projects/metasploitable/")
        self.console.print("• Metasploitable 3: https://github.com/rapid7/metasploitable3")
        self.console.print("• VulnHub: https://www.vulnhub.com")
    
    def show_github_resources(self):
        """显示GitHub资源"""
        self.console.print(Panel(
            "[bold green]🔧 GitHub测试资源[/bold green]",
            border_style="green"
        ))
        
        resources = [
            ("GitHub Security Lab", "https://securitylab.github.com"),
            ("Vulnerable代码库", "https://github.com/topics/vulnerable"),
            ("OWASP项目", "https://github.com/OWASP"),
            ("WebSec挑战", "https://github.com/topics/websec"),
        ]
        
        for name, url in resources:
            self.console.print(f"\n[cyan]{name}:[/cyan]")
            self.console.print(f"[yellow]{url}[/yellow]")
            
            if Confirm.ask(f"打开 {name}?", default=False):
                webbrowser.open(url)

def main():
    """主函数"""
    console.print("""
    ╔════════════════════════════════════════╗
    ║   🎓 合法测试环境管理器              ║
    ║   Legal Test Environment Manager     ║
    ╚════════════════════════════════════════╝
    """, style="bold cyan")
    
    manager = LegalTestEnvironmentManager()
    manager.show_main_menu()
    
    console.print("\n[green]👋 感谢使用！[/green]")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console.print("\n[yellow]⚠️ 程序被用户中断[/yellow]")
    except Exception as e:
        console.print(f"\n[red]❌ 错误: {e}[/red]")
        import traceback
        traceback.print_exc()

