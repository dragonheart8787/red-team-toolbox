#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CTF 快速啟動樣板（合規版）
- 目的：提供比賽用的「枚舉計畫」「字典建議」「旗標追蹤器」骨架
- 不包含 exploit 或惡意 payload，僅輸出計畫與記錄結構
"""

import os
import json
import time
import argparse
from pathlib import Path


def ensure_dir(p: Path) -> Path:
    p.mkdir(parents=True, exist_ok=True)
    return p


def suggest_wordlists(tech_fingerprint: dict) -> list:
    cms = (tech_fingerprint.get("cms") or "").lower()
    server = (tech_fingerprint.get("http_server") or "").lower()
    lang = (tech_fingerprint.get("lang") or "").lower()

    lists = [
        "SecLists/Discovery/Web-Content/common.txt",
        "SecLists/Discovery/Web-Content/big.txt",
    ]
    if "wordpress" in cms:
        lists += [
            "SecLists/Discovery/Web-Content/CMS/wp_plugins.txt",
            "SecLists/Discovery/Web-Content/CMS/wp_themes.txt",
        ]
    if "apache" in server:
        lists.append("SecLists/Discovery/Web-Content/Apache.fuzz.txt")
    if lang in {"php", "python", "node", "java"}:
        lists.append("SecLists/Discovery/Web-Content/common-params.txt")
    return lists


def build_enum_plan(target: str, tech_fingerprint: dict) -> dict:
    base = {
        "target": target,
        "http": [
            "whatweb http://TARGET",
            "whatweb https://TARGET",
            "ffuf -w WORDLIST -u http://TARGET/FUZZ -fc 404 -t 40",
            "ffuf -w WORDLIST -u https://TARGET/FUZZ -fc 404 -t 40",
        ],
        "dns": [
            "nslookup TARGET",
            "dig TARGET any",
        ],
        "notes": "將 TARGET 與 WORDLIST 置換後執行；可在 Proxy 下手動驗證。",
    }
    if tech_fingerprint:
        base["fingerprint"] = tech_fingerprint
        base["suggested_wordlists"] = suggest_wordlists(tech_fingerprint)
    return base


def init_flag_tracker() -> dict:
    return {
        "flags": [],
        "stats": {"found": 0, "submitted": 0},
    }


def main():
    parser = argparse.ArgumentParser(description="CTF 快速啟動樣板（合規版）")
    parser.add_argument("--target", required=True, help="目標 IP/域名/URL")
    parser.add_argument("--cms", default="", help="CMS 指紋（如 WordPress）")
    parser.add_argument("--server", default="", help="HTTP 伺服器（如 Apache/2.4.49）")
    parser.add_argument("--lang", default="", help="語言框架（如 PHP/Node/Java/Python）")
    parser.add_argument("--outdir", default="artifacts", help="輸出資料夾根目錄")
    args = parser.parse_args()

    root = Path(args.outdir)
    session_dir = ensure_dir(root / f"ctf_session_{int(time.time())}")

    fingerprint = {"cms": args.cms, "http_server": args.server, "lang": args.lang}
    enum_plan = build_enum_plan(args.target, fingerprint)
    flag_tracker = init_flag_tracker()

    (session_dir / "enum_plan.json").write_text(json.dumps(enum_plan, ensure_ascii=False, indent=2), encoding="utf-8")
    (session_dir / "flag_tracker.json").write_text(json.dumps(flag_tracker, ensure_ascii=False, indent=2), encoding="utf-8")
    (session_dir / "README.md").write_text(
        f"""# CTF Session\n\n- 目標: {args.target}\n- 指紋: {json.dumps(fingerprint, ensure_ascii=False)}\n\n檔案：\n- enum_plan.json — 枚舉計畫與建議字典\n- flag_tracker.json — 旗標追蹤器（手動更新）\n\n注意：本樣板僅提供合規的枚舉與記錄骨架，不含 exploit。\n""",
        encoding="utf-8",
    )

    print(f"[+] 已建立 CTF 樣板於: {session_dir}")


if __name__ == "__main__":
    main()


