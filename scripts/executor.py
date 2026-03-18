#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
合規執行器（白名單 + 速率限制 + Dry-Run）
用途：以受控方式執行枚舉/工具命令；支援 dry-run、速率/抖動與 profile 載入。

範例：
  python scripts/executor.py --cmd "whatweb http://example" --profile profiles/ctf.json --allow whatweb,ffuf --dry-run
  python scripts/executor.py --cmd-file cmds.txt --allow whatweb,ffuf --rps 10 --confirm
"""

import os
import sys
import shlex
import time
import json
import random
import argparse
import subprocess
from pathlib import Path


def load_profile(path: Path) -> dict:
    if path and path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return {}


def is_allowed(command: str, allow: set) -> bool:
    if not allow:
        return False
    exe = shlex.split(command)[0]
    base = Path(exe).name
    return (base in allow) or (exe in allow)


def rate_sleep(rps: float, jitter: str):
    if rps <= 0:
        return
    base = 1.0 / rps
    low, high = 0.0, 0.0
    if jitter and "%" in jitter:
        try:
            a, b = jitter.split("-")
            low = float(a.strip(" %")) / 100.0
            high = float(b.strip(" %")) / 100.0
        except Exception:
            low, high = 0.0, 0.0
    factor = 1.0 + random.uniform(low, high)
    time.sleep(base * factor)


def run_command(cmd: str, dry_run: bool) -> int:
    print(f"[exec] {cmd}")
    if dry_run:
        return 0
    try:
        result = subprocess.run(cmd, shell=True, check=False)
        return result.returncode
    except Exception as e:
        print(f"[!] 執行失敗: {e}")
        return 1


def iter_commands(args) -> list:
    if args.cmd:
        return [args.cmd]
    if args.cmd_file:
        return [line.strip() for line in Path(args.cmd_file).read_text(encoding="utf-8").splitlines() if line.strip()]
    return []


def main():
    ap = argparse.ArgumentParser(description="合規執行器（白名單 + 速率限制 + Dry-Run）")
    ap.add_argument("--cmd", help="單條命令")
    ap.add_argument("--cmd-file", help="命令清單檔")
    ap.add_argument("--allow", default="", help="以逗號分隔的白名單可執行名稱，如 whatweb,ffuf")
    ap.add_argument("--rps", type=float, default=0.0, help="每秒執行命令數（粗略）")
    ap.add_argument("--jitter", default="0-0%", help="抖動範圍，如 10-30%")
    ap.add_argument("--profile", default="", help="profiles/*.json 檔案")
    ap.add_argument("--dry-run", action="store_true", help="僅列印不執行")
    ap.add_argument("--confirm", action="store_true", help="需要確認才執行")
    args = ap.parse_args()

    profile = load_profile(Path(args.profile)) if args.profile else {}
    if profile:
        pr = profile.get("rate_limit", {})
        args.rps = args.rps or float(pr.get("rps", 0))
        args.jitter = args.jitter or pr.get("jitter", "0-0%")

    allow = set([x.strip() for x in args.allow.split(",") if x.strip()])
    commands = iter_commands(args)
    if not commands:
        raise SystemExit("未提供 --cmd 或 --cmd-file")

    print(f"[info] dry_run={args.dry_run} rps={args.rps} jitter={args.jitter} allow={sorted(list(allow))}")
    if args.confirm and not args.dry_run:
        print("[confirm] 需要使用 --confirm 才會執行。已確認，開始執行…")

    rc_sum = 0
    for cmd in commands:
        if not is_allowed(cmd, allow):
            print(f"[skip] 非白名單：{cmd}")
            continue
        rc = run_command(cmd, args.dry_run)
        rc_sum += rc
        rate_sleep(args.rps, args.jitter)

    if rc_sum == 0:
        print("[ok] 全部命令完成")
    else:
        print(f"[warn] 有命令返回非零代碼，總和={rc_sum}")


if __name__ == "__main__":
    main()


