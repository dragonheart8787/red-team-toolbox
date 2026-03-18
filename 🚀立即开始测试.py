#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🚀 立即开始测试 - 一键启动测试环境并攻击
"""

import os
import sys
import time
import subprocess
import webbrowser
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.prompt import Confirm, Prompt

console = Console()

def check_docker():
    """检查Docker是否安装"""
    try:
        result = subprocess.run("docker --version", shell=True, capture_output=True, text=True, timeout=5)
        if result.returncode == 0:
            console.print(f"[green]✅ Docker已安装: {result.stdout.strip()}[/green]")
            return True
        return False
    except:
        return False

def check_port_open(port):
    """检查端口是否被占用"""
    import socket
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex(('127.0.0.1', port))
        sock.close()
        return result == 0
    except:
        return False

def start_dvwa():
    """启动DVWA"""
    console.print("\n[cyan]🐳 正在启动 DVWA 容器...[/cyan]")
    
    # 检查80端口
    if check_port_open(80):
        console.print("[yellow]⚠️ 端口 80 已被占用，使用端口 8080[/yellow]")
        port = 8080
        cmd = "docker run -d -p 8080:80 --name dvwa_test vulnerables/web-dvwa"
    else:
        port = 80
        cmd = "docker run -d -p 80:80 --name dvwa_test vulnerables/web-dvwa"
    
    try:
        console.print("[yellow]正在拉取Docker镜像（首次运行需要1-2分钟）...[/yellow]")
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=300)
        
        if result.returncode == 0:
            console.print("[green]✅ DVWA 已成功启动！[/green]")
            console.print(f"[cyan]访问地址: http://localhost:{port if port != 80 else ''}[/cyan]")
            console.print("[cyan]默认账号: admin / password[/cyan]")
            
            # 等待容器完全启动
            console.print("\n[yellow]等待容器完全启动...[/yellow]")
            for i in range(5, 0, -1):
                console.print(f"[dim]{i}秒...[/dim]")
                time.sleep(1)
            
            return port
        else:
            # 可能容器已存在，尝试启动
            console.print("[yellow]容器可能已存在，尝试启动...[/yellow]")
            subprocess.run("docker start dvwa_test", shell=True, capture_output=True)
            time.sleep(3)
            return port
    except subprocess.TimeoutExpired:
        console.print("[yellow]⚠️ Docker拉取超时，但容器可能正在后台启动[/yellow]")
        return port
    except Exception as e:
        console.print(f"[red]❌ 启动失败: {e}[/red]")
        return None

def open_browser(port):
    """打开浏览器"""
    url = f"http://localhost" if port == 80 else f"http://localhost:{port}"
    console.print(f"\n[cyan]🌐 正在打开浏览器: {url}[/cyan]")
    try:
        webbrowser.open(url)
        console.print("[green]✅ 浏览器已打开[/green]")
        return True
    except:
        console.print(f"[yellow]⚠️ 请手动访问: {url}[/yellow]")
        return False

def run_htb_attack(target_host):
    """运行HTB攻击"""
    console.print("\n[bold cyan]🎯 准备启动 HTB 自动攻击工具...[/bold cyan]")
    
    # 创建临时攻击脚本
    attack_script = """
import sys
sys.path.insert(0, '.')

from rich.console import Console
console = Console()

try:
    console.print("[bold cyan]🎯 启动 HTB 自动攻击工具[/bold cyan]\\n")
    
    from crto_red_team_assistant import HTBAutoAttacker
    
    console.print(f"[yellow]目标: {target}[/yellow]")
    console.print("[yellow]模式: 快速攻击[/yellow]\\n")
    
    attacker = HTBAutoAttacker("{target}", "1")
    attacker.execute_full_attack_chain()
    
except ImportError as e:
    console.print(f"[red]❌ 导入失败: {{e}}[/red]")
    console.print("[yellow]提示: 请确保在正确的目录下运行[/yellow]")
except Exception as e:
    console.print(f"[red]❌ 攻击失败: {{e}}[/red]")
    import traceback
    traceback.print_exc()
""".replace("{target}", target_host)
    
    with open("temp_quick_attack.py", "w", encoding="utf-8") as f:
        f.write(attack_script)
    
    console.print("[green]✅ 攻击脚本已生成: temp_quick_attack.py[/green]")
    console.print("\n[bold yellow]─────────────────────────────────────[/bold yellow]")
    console.print("[bold cyan]开始自动攻击...[/bold cyan]")
    console.print("[bold yellow]─────────────────────────────────────[/bold yellow]\n")
    
    try:
        # 运行攻击脚本
        subprocess.run([sys.executable, "temp_quick_attack.py"])
    except KeyboardInterrupt:
        console.print("\n[yellow]⚠️ 攻击被用户中断[/yellow]")
    except Exception as e:
        console.print(f"\n[red]❌ 执行失败: {e}[/red]")
    finally:
        # 清理临时文件
        try:
            os.remove("temp_quick_attack.py")
        except:
            pass

def quick_test_without_docker():
    """无Docker的快速测试"""
    console.print("\n[cyan]没有Docker？没关系！[/cyan]")
    console.print("[yellow]您可以选择以下方式：[/yellow]\n")
    
    console.print("1. [cyan]安装Docker (推荐)[/cyan]")
    console.print("   Windows: https://www.docker.com/products/docker-desktop")
    console.print("   安装后重新运行此脚本\n")
    
    console.print("2. [cyan]使用在线平台[/cyan]")
    console.print("   • TryHackMe: https://tryhackme.com (免费)")
    console.print("   • HackTheBox: https://www.hackthebox.com (部分免费)\n")
    
    console.print("3. [cyan]测试远程目标[/cyan]")
    if Confirm.ask("   是否有远程测试目标?"):
        target = Prompt.ask("   [yellow]请输入目标IP[/yellow]")
        if target:
            run_htb_attack(target)

def main():
    """主函数"""
    console.clear()
    console.print(Panel.fit(
        "[bold green]🚀 立即开始测试[/bold green]\n"
        "[cyan]自动启动测试环境并进行攻击[/cyan]\n"
        "[yellow]完全自动化 • 一键完成[/yellow]",
        border_style="green"
    ))
    
    console.print("\n[bold cyan]步骤 1/3: 环境检查[/bold cyan]")
    console.print("─" * 60)
    
    # 检查Docker
    has_docker = check_docker()
    
    if not has_docker:
        console.print("[yellow]⚠️ 未检测到Docker[/yellow]")
        quick_test_without_docker()
        return
    
    console.print("\n[bold cyan]步骤 2/3: 启动测试环境[/bold cyan]")
    console.print("─" * 60)
    
    # 检查是否已有环境在运行
    if check_port_open(80):
        console.print("[green]✅ 检测到本地80端口已有服务运行[/green]")
        if Confirm.ask("是否直接测试 localhost?", default=True):
            target = "localhost"
            port = 80
        else:
            port = start_dvwa()
            if not port:
                return
            target = "localhost" if port == 80 else f"localhost"
    else:
        # 启动DVWA
        port = start_dvwa()
        if not port:
            console.print("[red]❌ 无法启动测试环境[/red]")
            return
        target = "localhost"
    
    # 打开浏览器
    if Confirm.ask("\n是否在浏览器中打开测试环境?", default=True):
        open_browser(port)
        console.print("\n[bold yellow]提示:[/bold yellow]")
        console.print("  1. 使用账号 [cyan]admin[/cyan] / [cyan]password[/cyan] 登录")
        console.print("  2. 点击 [cyan]Create / Reset Database[/cyan]")
        console.print("  3. 设置安全级别为 [cyan]Low[/cyan]")
        console.print("\n[dim]按 Enter 继续到下一步...[/dim]")
        input()
    
    console.print("\n[bold cyan]步骤 3/3: 启动自动攻击[/bold cyan]")
    console.print("─" * 60)
    
    if Confirm.ask("是否使用 HTB 工具自动攻击测试环境?", default=True):
        run_htb_attack(target)
    else:
        console.print("\n[cyan]您可以手动测试环境：[/cyan]")
        console.print(f"  访问: http://{target if port == 80 else target + ':' + str(port)}")
        console.print(f"  账号: admin / password")
        console.print("\n[cyan]或稍后运行 HTB 工具：[/cyan]")
        console.print("  python crto_red_team_assistant.py")
        console.print("  选择 14 (HTB自动攻击)")
        console.print(f"  输入: {target}")
    
    console.print("\n[bold green]═══════════════════════════════════════[/bold green]")
    console.print("[bold green]🎉 测试完成！[/bold green]")
    console.print("[bold green]═══════════════════════════════════════[/bold green]")
    
    # 清理说明
    console.print("\n[yellow]💡 温馨提示：[/yellow]")
    console.print("  停止容器: [cyan]docker stop dvwa_test[/cyan]")
    console.print("  删除容器: [cyan]docker rm dvwa_test[/cyan]")
    console.print("  查看容器: [cyan]docker ps[/cyan]")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console.print("\n[yellow]⚠️ 程序被用户中断[/yellow]")
    except Exception as e:
        console.print(f"\n[red]❌ 错误: {e}[/red]")
        import traceback
        traceback.print_exc()

