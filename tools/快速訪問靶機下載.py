#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
📥 快速訪問靶機下載页面
Quick Access to Vulnerable Machine Downloads
"""

import webbrowser
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()

def main():
    console.print(Panel.fit(
        "[bold cyan]📥 VulnHub 靶機快速下載[/bold cyan]\n"
        "[yellow]选择靶機，自動打开下載页面[/yellow]",
        border_style="cyan"
    ))
    
    machines = {
        "1": {
            "name": "Kioptrix: Level 1",
            "difficulty": "⭐⭐ 简单",
            "url": "https://www.vulnhub.com/entry/kioptrix-level-1-1,22/"
        },
        "2": {
            "name": "Mr-Robot: 1",
            "difficulty": "⭐⭐⭐ 中等",
            "url": "https://www.vulnhub.com/entry/mr-robot-1,151/"
        },
        "3": {
            "name": "PwnLab: init",
            "difficulty": "⭐⭐⭐ 中等",
            "url": "https://www.vulnhub.com/entry/pwnlab-init,158/"
        },
        "4": {
            "name": "Stapler: 1",
            "difficulty": "⭐⭐⭐ 中等",
            "url": "https://www.vulnhub.com/entry/stapler-1,150/"
        },
        "5": {
            "name": "SickOs: 1.2",
            "difficulty": "⭐⭐⭐⭐ 困难",
            "url": "https://www.vulnhub.com/entry/sickos-12,144/"
        },
        "6": {
            "name": "Brainpan: 1",
            "difficulty": "⭐⭐⭐ 中等",
            "url": "https://www.vulnhub.com/entry/brainpan-1,51/"
        },
        "7": {
            "name": "Metasploitable 2",
            "difficulty": "⭐⭐⭐ 中等",
            "url": "https://sourceforge.net/projects/metasploitable/files/Metasploitable2/"
        },
        "8": {
            "name": "VulnHub 主页（浏览所有）",
            "difficulty": "各异",
            "url": "https://www.vulnhub.com/"
        }
    }
    
    table = Table(title="🎯 推荐靶機")
    table.add_column("编号", justify="center", style="cyan", width=6)
    table.add_column("靶機名称", style="yellow", width=30)
    table.add_column("难度", justify="center", style="magenta", width=15)
    
    for num, machine in machines.items():
        table.add_row(num, machine["name"], machine["difficulty"])
    
    console.print(table)
    console.print("\n[cyan]提示：选择后会在浏览器中打开下載页面[/cyan]")
    
    choice = console.input("\n[yellow]请选择 [1-8] 或 0 退出: [/yellow]").strip()
    
    if choice == "0":
        console.print("[green]👋 再见！[/green]")
        return
    
    if choice in machines:
        machine = machines[choice]
        console.print(f"\n[green]✅ 打开: {machine['name']}[/green]")
        console.print(f"[yellow]URL: {machine['url']}[/yellow]\n")
        
        webbrowser.open(machine["url"])
        
        console.print("[cyan]下載提示：[/cyan]")
        console.print("1. 点击页面上的 Download 按钮")
        console.print("2. 选择一个 Mirror（镜像源）")
        console.print("3. 下載 .ova 或 .7z 文件")
        console.print("4. 下載完成后导入 VirtualBox\n")
        
        console.print("[yellow]需要使用帮助？[/yellow]")
        console.print("查看: ✅已验证-本地HTB級別靶機清单.txt\n")
    else:
        console.print("[red]❌ 无效选择[/red]")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console.print("\n[yellow]⚠️ 已取消[/yellow]")
    except Exception as e:
        console.print(f"\n[red]❌ 錯誤: {e}[/red]")

