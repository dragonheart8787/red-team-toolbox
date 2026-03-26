#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""快速測試 - 简化版"""

import subprocess
import sys
from rich.console import Console
from rich.panel import Panel

console = Console()

console.print(Panel.fit(
    "[bold green]🚀 快速測試模式[/bold green]\n"
    "[cyan]直接使用 HTB 工具測試 localhost[/cyan]",
    border_style="green"
))

console.print("\n[yellow]正在准备測試環境...[/yellow]\n")

# 创建简单的測試腳本
test_script = """
from crto_red_team_assistant import HTBAutoAttacker
from rich.console import Console

console = Console()
console.print("[bold cyan]🎯 HTB 自動攻擊測試[/bold cyan]\\n")
console.print("[yellow]目標: localhost[/yellow]")
console.print("[yellow]模式: 快速攻擊[/yellow]\\n")

try:
    attacker = HTBAutoAttacker("127.0.0.1", "1")
    attacker.execute_full_attack_chain()
except Exception as e:
    console.print(f"[red]錯誤: {e}[/red]")
    import traceback
    traceback.print_exc()
"""

with open("temp_test.py", "w", encoding="utf-8") as f:
    f.write(test_script)

console.print("[green]✅ 測試腳本已准备[/green]")
console.print("[cyan]正在啟動攻擊...[/cyan]\n")
console.print("="*60 + "\n")

try:
    subprocess.run([sys.executable, "temp_test.py"])
except KeyboardInterrupt:
    console.print("\n[yellow]測試被中断[/yellow]")
except Exception as e:
    console.print(f"\n[red]錯誤: {e}[/red]")
finally:
    import os
    try:
        os.remove("temp_test.py")
    except:
        pass

console.print("\n" + "="*60)
console.print("[bold green]🎉 測試完成！[/bold green]")
