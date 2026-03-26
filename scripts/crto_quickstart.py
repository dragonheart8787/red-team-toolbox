#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CRTO 快速啟動樣板（合規版）
- 目的：提供考場/實驗室用的「AD/內網枚舉計畫」「證據清單」「Runbook 草稿」骨架
- 不包含 exploit 或惡意 payload，僅輸出計畫、命令樣例與記錄結構
"""

import os
import json
import time
import argparse
from pathlib import Path


def ensure_dir(p: Path) -> Path:
    p.mkdir(parents=True, exist_ok=True)
    return p


def build_ad_enum_plan(domain: str) -> dict:
    return {
        "domain": domain,
        "discovery": [
            "nltest /dclist:{DOMAIN}",
            "nltest /dsgetdc:{DOMAIN}",
            "whoami /all",
            "ipconfig /all",
        ],
        "ldap": [
            "ldapsearch -x -H ldap://DC -b dc=example,dc=local",
        ],
        "bloodhound": [
            "SharpHound.exe -c All",
            "neo4j console # 本機或已備用的環境",
            "BloodHound --analysis 'Find Shortest Paths to Domain Admins'",
        ],
        "impacket_helpers": [
            "GetUserSPNs.py {DOMAIN}/user:pass -dc-ip DC --request",
            "secretsdump.py {DOMAIN}/user:pass@TARGET",
        ],
        "notes": "請替換 {DOMAIN}/DC/TARGET 與憑證佔位符；僅在授權環境使用。",
    }


def runbook_skeleton(domain: str) -> dict:
    return {
        "steps": [
            {
                "goal": "域基本資訊收集",
                "command": "whoami /all",
                "evidence_ref": "whoami_all.txt",
                "mitre_id": "T1087",
                "key_findings": [],
                "next_actions": ["整理帳戶/群組權限"]
            }
        ]
    }


def evidence_index() -> dict:
    return {"items": [], "hashes": {}}


def main():
    parser = argparse.ArgumentParser(description="CRTO 快速啟動樣板（合規版）")
    parser.add_argument("--domain", required=True, help="AD 網域（如 corp.local）")
    parser.add_argument("--outdir", default="artifacts", help="輸出資料夾根目錄")
    args = parser.parse_args()

    root = Path(args.outdir)
    session_dir = ensure_dir(root / f"crto_session_{int(time.time())}")

    enum_plan = build_ad_enum_plan(args.domain)
    runbook = runbook_skeleton(args.domain)
    evid = evidence_index()

    (session_dir / "ad_enum_plan.json").write_text(json.dumps(enum_plan, ensure_ascii=False, indent=2), encoding="utf-8")
    (session_dir / "runbook.json").write_text(json.dumps(runbook, ensure_ascii=False, indent=2), encoding="utf-8")
    (session_dir / "evidence_index.json").write_text(json.dumps(evid, ensure_ascii=False, indent=2), encoding="utf-8")
    (session_dir / "README.md").write_text(
        f"""# CRTO Session\n\n- 網域: {args.domain}\n\n檔案：\n- ad_enum_plan.json — AD/內網枚舉計畫（命令樣例，不含 exploit）\n- runbook.json — Runbook 草稿骨架（可與 LLM 產生報告）\n- evidence_index.json — 證據索引（之後逐步填入雜湊/時間戳）\n\n注意：本樣板僅提供合規的枚舉與記錄骨架，不含 exploit。\n""",
        encoding="utf-8",
    )

    print(f"[+] 已建立 CRTO 樣板於: {session_dir}")


if __name__ == "__main__":
    main()


