#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🚀 一键測試腳本
自動检查環境、下載DVWA、啟動測試

使用方法：python 一键測試.py
"""

import os
import sys
import time
import subprocess
import socket
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn

console = Console()

def check_docker():
    """检查Docker是否安裝并運行"""
    try:
        # 检查Docker命令是否存在
        result = subprocess.run(
            ["docker", "--version"],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode != 0:
            return False
        
        # 检查Docker引擎是否運行
        result = subprocess.run(
            ["docker", "ps"],
            capture_output=True,
            text=True,
            timeout=5
        )
        return result.returncode == 0
    except:
        return False

def check_port(port):
    """检查端口是否开放"""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex(('127.0.0.1', port))
        sock.close()
        return result == 0
    except:
        return False

def install_docker_guide():
    """Docker安裝/啟動指南"""
    console.print("\n[yellow]⚠️ Docker 未運行[/yellow]\n")
    
    # 尝试检查Docker版本，判断是未安裝还是未啟動
    try:
        result = subprocess.run(
            ["docker", "--version"],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode == 0:
            # Docker已安裝但未運行
            console.print("[bold red]Docker Desktop 未啟動！[/bold red]\n")
            console.print("[cyan]请按以下步骤操作：[/cyan]")
            console.print("1. 按 Win 键")
            console.print("2. 搜索 'Docker Desktop'")
            console.print("3. 点击打开")
            console.print("4. 等待左下角显示 'Engine running' (约2-3分钟)")
            console.print("5. 再次運行此腳本\n")
            console.print("[yellow]💡 提示: Docker Desktop 必须保持運行状态[/yellow]\n")
            sys.exit(1)
    except:
        pass
    
    # Docker未安裝
    console.print("[cyan]Docker 未安裝，请先安裝:[/cyan]")
    console.print("1. 訪問: https://www.docker.com/products/docker-desktop")
    console.print("2. 下載并安裝 Docker Desktop for Windows")
    console.print("3. 重启计算机")
    console.print("4. 啟動 Docker Desktop")
    console.print("5. 再次運行此腳本\n")
    
    choice = console.input("[yellow]是否现在打开下載页面? (y/n): [/yellow]").lower()
    if choice == 'y':
        import webbrowser
        webbrowser.open("https://www.docker.com/products/docker-desktop")
    
    sys.exit(1)

def download_dvwa():
    """下載并啟動DVWA"""
    console.print("\n[bold cyan]📦 正在下載 DVWA...[/bold cyan]")
    
    try:
        # 停止并删除旧容器
        subprocess.run(["docker", "stop", "dvwa"], capture_output=True, timeout=10)
        subprocess.run(["docker", "rm", "dvwa"], capture_output=True, timeout=10)
        
        # 拉取镜像
        console.print("[yellow]下載中... (首次下載约需2-3分钟)[/yellow]")
        result = subprocess.run(
            ["docker", "pull", "vulnerables/web-dvwa"],
            capture_output=True,
            text=True,
            timeout=300
        )
        
        if result.returncode != 0:
            console.print(f"[red]❌ 下載失敗: {result.stderr}[/red]")
            return False
        
        console.print("[green]✅ 下載完成[/green]")
        
        # 啟動容器
        console.print("[yellow]正在啟動 DVWA 容器...[/yellow]")
        result = subprocess.run([
            "docker", "run", "-d",
            "--name", "dvwa",
            "-p", "80:80",
            "vulnerables/web-dvwa"
        ], capture_output=True, text=True, timeout=30)
        
        if result.returncode != 0:
            console.print(f"[red]❌ 啟動失敗: {result.stderr}[/red]")
            return False
        
        console.print("[green]✅ DVWA 啟動成功[/green]")
        
        # 等待服务就绪
        console.print("[yellow]等待服务啟動... (约10秒)[/yellow]")
        for i in range(10):
            if check_port(80):
                console.print("[green]✅ DVWA 已就绪！[/green]")
                return True
            time.sleep(1)
        
        console.print("[yellow]⚠️ 服务可能需要更多时间啟動[/yellow]")
        return True
        
    except subprocess.TimeoutExpired:
        console.print("[red]❌ 操作超时[/red]")
        return False
    except Exception as e:
        console.print(f"[red]❌ 錯誤: {e}[/red]")
        return False

def start_dvwa_if_needed():
    """如果DVWA已存在但未運行，则啟動它"""
    try:
        # 检查容器是否存在
        result = subprocess.run(
            ["docker", "ps", "-a", "--filter", "name=dvwa", "--format", "{{.Names}}"],
            capture_output=True,
            text=True,
            timeout=5
        )
        
        if "dvwa" in result.stdout:
            # 容器存在，检查是否運行
            result = subprocess.run(
                ["docker", "ps", "--filter", "name=dvwa", "--format", "{{.Names}}"],
                capture_output=True,
                text=True,
                timeout=5
            )
            
            if "dvwa" not in result.stdout:
                # 容器存在但未運行，啟動它
                console.print("[yellow]正在啟動已存在的 DVWA 容器...[/yellow]")
                subprocess.run(["docker", "start", "dvwa"], timeout=10)
                time.sleep(5)
                return True
        
        return False
    except:
        return False

def run_test():
    """運行測試"""
    console.print("\n[bold green]🚀 啟動滲透測試...[/bold green]\n")
    
    # 啟動主程序
    try:
        # 导入主程序
        import crto_red_team_assistant
        from crto_red_team_assistant import CRTORedTeamAssistant
        
        # 创建实例
        assistant = CRTORedTeamAssistant()
        
        # 自動運行本地測試
        console.print("[cyan]自動執行本地測試...[/cyan]\n")
        
        # 模拟选择本地測試
        assistant.local_test_menu()
        
    except ImportError:
        console.print("[yellow]⚠️ 无法自動運行測試[/yellow]")
        console.print("[cyan]请手动運行:[/cyan]")
        console.print("  python crto_red_team_assistant.py")
        console.print("  然后选择: 15")

def open_browser():
    """打开浏览器訪問DVWA"""
    console.print("\n[cyan]📱 DVWA 訪問資訊:[/cyan]")
    console.print("  地址: http://localhost")
    console.print("  帐号: admin")
    console.print("  密码: password")
    console.print("  提示: 首次訪問需点击 'Create / Reset Database'\n")
    
    choice = console.input("[yellow]是否现在打开浏览器? (y/n): [/yellow]").lower()
    if choice == 'y':
        import webbrowser
        webbrowser.open("http://localhost")

def main():
    """主函数"""
    console.print(Panel.fit(
        "[bold green]🚀 一键測試系統[/bold green]\n"
        "[cyan]自動检查環境、下載DVWA、啟動測試[/cyan]",
        border_style="green"
    ))
    
    # 步骤1: 检查Docker
    console.print("\n[bold cyan]步骤 1/4: 检查 Docker[/bold cyan]")
    if not check_docker():
        install_docker_guide()
        return
    console.print("[green]✅ Docker 已安裝[/green]")
    
    # 步骤2: 检查DVWA
    console.print("\n[bold cyan]步骤 2/4: 检查測試環境[/bold cyan]")
    
    if check_port(80):
        console.print("[green]✅ 檢測到運行中的服务 (端口 80)[/green]")
    else:
        console.print("[yellow]⚠️ 未檢測到測試環境[/yellow]")
        
        # 尝试啟動已存在的容器
        if not start_dvwa_if_needed():
            # 需要下載
            choice = console.input("\n[yellow]是否下載并安裝 DVWA? (y/n): [/yellow]").lower()
            if choice != 'y':
                console.print("[yellow]已取消[/yellow]")
                return
            
            if not download_dvwa():
                console.print("\n[red]❌ DVWA 安裝失敗[/red]")
                console.print("[cyan]请尝试手动安裝:[/cyan]")
                console.print("  docker run -d --name dvwa -p 80:80 vulnerables/web-dvwa")
                return
    
    # 步骤3: 打开浏览器
    console.print("\n[bold cyan]步骤 3/4: 訪問測試環境[/bold cyan]")
    open_browser()
    
    # 步骤4: 運行測試
    console.print("\n[bold cyan]步骤 4/4: 啟動滲透測試[/bold cyan]")
    
    console.print("\n[cyan]选择測試方式:[/cyan]")
    console.print("[yellow]1.[/yellow] 自動測試 (推荐)")
    console.print("[yellow]2.[/yellow] 手动運行主程序")
    console.print("[yellow]3.[/yellow] 仅浏览器測試")
    
    choice = console.input("\n[yellow]请选择 [1-3]: [/yellow]").strip() or "1"
    
    if choice == "1":
        console.print("\n[yellow]正在啟動自動測試...[/yellow]")
        console.print("[dim]提示: 程序啟動后选择 15 进行本地測試[/dim]\n")
        time.sleep(2)
        
        # 運行主程序
        os.system("python crto_red_team_assistant.py")
        
    elif choice == "2":
        console.print("\n[cyan]请運行以下命令:[/cyan]")
        console.print("  python crto_red_team_assistant.py")
        console.print("\n[cyan]然后选择: 15 (本地測試)[/cyan]")
    else:
        console.print("\n[green]✅ 已完成！可以在浏览器中測試 DVWA[/green]")
    
    # 完成
    console.print("\n[bold green]🎉 一键測試設置完成！[/bold green]\n")
    console.print("[cyan]下次使用:[/cyan]")
    console.print("  • 如果 DVWA 已安裝: python 一键測試.py 直接開始")
    console.print("  • 或手动運行: python crto_red_team_assistant.py → 选择 15")
    console.print("\n[cyan]Docker 管理:[/cyan]")
    console.print("  • 停止: docker stop dvwa")
    console.print("  • 啟動: docker start dvwa")
    console.print("  • 删除: docker rm dvwa")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console.print("\n[yellow]⚠️ 已取消[/yellow]")
    except Exception as e:
        console.print(f"\n[red]❌ 錯誤: {e}[/red]")
        import traceback
        traceback.print_exc()

