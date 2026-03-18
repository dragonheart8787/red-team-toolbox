#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CTF Pwn 計畫模板（合規版）
- 內容：目標檔案分析步驟、IO 測試腳手架、記錄框架
- 不產出 exploit，僅提供分析與測試骨架
"""

import json
import time
import argparse
from pathlib import Path


def ensure_dir(p: Path) -> Path:
    p.mkdir(parents=True, exist_ok=True)
    return p


def pwn_plan(binary_name: str) -> dict:
    return {
        "binary": binary_name,
        "static_analysis": [
            "file BINARY",
            "checksec --file=BINARY",
            "strings -a BINARY | head -n 200",
        ],
        "runtime_checks": [
            "gdb -q BINARY",
            "ltrace ./BINARY < sample_input",
            "strace -f ./BINARY < sample_input",
        ],
        "io_scaffold": {
            "subprocess": "python - <<PY\nimport subprocess; p=subprocess.Popen(['./BINARY'],stdin=subprocess.PIPE,stdout=subprocess.PIPE); out,_=p.communicate(b'hello\n'); print(out)\nPY",
            "expected_behavior": [
                "啟動後等待輸入",
                "格式化輸出無崩潰",
                "異常輸入行為（長度/非預期字元）記錄"
            ]
        },
        "matrix": {
            "protections": ["NX","PIE","RELRO","Canary"],
            "io_modes": ["stdin","tcp","udp"],
            "crash_points": ["格式化字串","邊界溢位","指標解參考"],
            "file_ops": ["config","temp","log"]
        },
        "success_criteria": [
            "完成保護機制盤點",
            "建立最小可行 IO 腳手架",
            "識別至少 1 個可疑輸入處理點"
        ],
        "evidence_plan": [
            {"name": "checksec.txt", "desc": "保護機制輸出"},
            {"name": "strings_top.txt", "desc": "關鍵字串"},
            {"name": "gdb_notes.md", "desc": "斷點/回溯記錄"}
        ],
        "notes": "在授權比賽環境下進行；此模板不含 exploit。",
    }


def main():
    ap = argparse.ArgumentParser(description="CTF Pwn 計畫模板（合規版）")
    ap.add_argument("--binary", required=True)
    ap.add_argument("--outdir", default="artifacts")
    args = ap.parse_args()

    out = ensure_dir(Path(args.outdir) / f"ctf_pwn_{int(time.time())}")
    plan = pwn_plan(args.binary)
    (out / "pwn_plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf-8")
    (out / "README.md").write_text(
        f"""# CTF Pwn Template\n\n- 標的: {args.binary}\n\n檔案：\n- pwn_plan.json — 靜態/動態分析步驟與 IO 腳手架指引\n\n注意：本模板僅供合規分析，不含 exploit。\n""",
        encoding="utf-8",
    )
    print(f"[+] 已輸出 Pwn 模板至: {out}")


if __name__ == "__main__":
    main()


