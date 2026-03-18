#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CTF Web 專用模板（合規版）
- 內容：Web 指紋 → 字典建議 → 枚舉命令清單 → 旗標與進度追蹤
- 不含 exploit，僅提供計畫與記錄骨架
"""

import json
import time
import argparse
from pathlib import Path


def ensure_dir(p: Path) -> Path:
    p.mkdir(parents=True, exist_ok=True)
    return p


def web_plan(target: str, tech: dict) -> dict:
    cms = (tech.get("cms") or "").lower()
    server = (tech.get("server") or "").lower()
    lang = (tech.get("lang") or "").lower()

    dictionaries = [
        "SecLists/Discovery/Web-Content/common.txt",
        "SecLists/Discovery/Web-Content/raft-large-directories.txt",
        "SecLists/Discovery/Web-Content/raft-large-files.txt",
    ]
    if "wordpress" in cms:
        dictionaries += [
            "SecLists/Discovery/Web-Content/CMS/wp_plugins.txt",
            "SecLists/Discovery/Web-Content/CMS/wp_themes.txt",
        ]
    if "apache" in server:
        dictionaries.append("SecLists/Discovery/Web-Content/Apache.fuzz.txt")
    if lang in {"php", "python", "node", "java"}:
        dictionaries.append("SecLists/Discovery/Web-Content/common-params.txt")

    enum_cmds = [
        "whatweb http://TARGET",
        "whatweb https://TARGET",
        "ffuf -w WORDLIST -u http://TARGET/FUZZ -fc 404 -t 60",
        "ffuf -w WORDLIST -u https://TARGET/FUZZ -fc 404 -t 60",
        "gobuster dir -u http://TARGET -w WORDLIST -t 60",
    ]

    return {
        "target": target,
        "tech": tech,
        "dictionaries": dictionaries,
        "enum_commands": enum_cmds,
        "checks": {
            "fingerprinting": [
                "確認 HTTP/HTTPS 皆可訪問",
                "判斷是否存在 WAF/速率限制",
                "識別框架/CMS/登入端點"
            ],
            "content_discovery": [
                "目錄與檔案枚舉（多字典對比）",
                "常見備份檔/環境檔/.git/.svn 檢查",
                "靜態資源映射（js map、sourcemap）"
            ],
            "input_points": [
                "表單/參數/Upload/JSON API 列表",
                "404/401/403 行為差異與繞回頁",
                "CORS/Headers 安全性檢查"
            ]
        },
        "success_criteria": [
            "列出 ≥20 個有效端點並標記敏感度",
            "至少 3 個可交互輸入點（含參數名稱）",
            "完成技術棧指紋與版本（若可）"
        ],
        "evidence_plan": [
            {"name": "whatweb_http.txt", "desc": "whatweb http 輸出"},
            {"name": "ffuf_top.json", "desc": "ffuf 前 200 結果"},
            {"name": "headers.txt", "desc": "關鍵 Header 匯總"}
        ],
        "rate_limit": {"rps": 60, "burst": 120, "jitter": "10-30%"},
        "opsec_guidelines": [
            "遵守比賽/場域速率規範",
            "避免對外部未授權資源",
            "所有請求記錄於 Proxy 供審計"
        ],
        "manual_steps": [
            "以瀏覽器/Proxy 驗證高價值端點",
            "審閱 JavaScript 發現隱藏 API",
            "記錄可疑錯誤訊息與堆疊"
        ],
        "tooling_suggestions": [
            "whatweb、wappalyzer-cli、ffuf、gobuster、feroxbuster",
            "瀏覽器 DevTools、Burp/ZAP（僅記錄與驗證）"
        ],
        "notes": "替換 TARGET/WORDLIST；可結合 Proxy 進行手動驗證與備註",
    }


def main():
    ap = argparse.ArgumentParser(description="CTF Web 專用模板（合規版）")
    ap.add_argument("--target", required=True)
    ap.add_argument("--cms", default="")
    ap.add_argument("--server", default="")
    ap.add_argument("--lang", default="")
    ap.add_argument("--outdir", default="artifacts")
    args = ap.parse_args()

    out = ensure_dir(Path(args.outdir) / f"ctf_web_{int(time.time())}")
    tech = {"cms": args.cms, "server": args.server, "lang": args.lang}
    plan = web_plan(args.target, tech)

    (out / "web_plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf-8")
    (out / "README.md").write_text(
        f"""# CTF Web Template\n\n- 目標: {args.target}\n- 指紋: {json.dumps(tech, ensure_ascii=False)}\n\n- web_plan.json — 字典/命令/備註\n\n注意：本模板僅供合規枚舉，不含 exploit。\n""",
        encoding="utf-8",
    )
    print(f"[+] 已輸出 Web 模板至: {out}")


if __name__ == "__main__":
    main()


