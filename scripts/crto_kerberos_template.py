#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CRTO Kerberos 專項計畫模板（合規版）
- 內容：授權實驗室下的 Kerberos 相關枚舉/記錄骨架（不包含 exploit）
"""

import json
import time
import argparse
from pathlib import Path


def ensure_dir(p: Path) -> Path:
    p.mkdir(parents=True, exist_ok=True)
    return p


def kerberos_plan(domain: str) -> dict:
    return {
        "domain": domain,
        "enumeration": [
            "setspn -Q */*",
            "GetUserSPNs.py {DOMAIN}/user:pass -dc-ip DC",
            "GetNPUsers.py {DOMAIN}/userlist.txt -dc-ip DC -format hashcat",
        ],
        "tickets": [
            "klist /realm {DOMAIN}",
            "Rubeus.exe triage",
        ],
        "workflow": [
            "確認域與 DC 可達/時鐘同步",
            "查詢 SPN 列表並記錄服務帳戶",
            "驗證是否允許匿名/預驗證關聯",
            "收斂高價值目標並標記證據需求"
        ],
        "success_criteria": [
            "輸出 SPN 與預驗證摘要",
            "完成票據與快取清單",
            "生成後續 Runbook 草稿"
        ],
        "evidence_plan": [
            {"name": "spn_list.txt", "desc": "SPN 查詢輸出"},
            {"name": "tickets.txt", "desc": "票據 triage"}
        ],
        "safety": [
            "僅於授權 Lab/考試環境執行",
            "遵守速率與帳號鎖定策略",
            "保護憑證與票據，不外傳"
        ],
        "notes": "替換 {DOMAIN}/DC 與憑證占位符；僅在授權 Lab 環境使用。",
    }


def main():
    ap = argparse.ArgumentParser(description="CRTO Kerberos 專項計畫模板（合規版）")
    ap.add_argument("--domain", required=True)
    ap.add_argument("--outdir", default="artifacts")
    args = ap.parse_args()

    out = ensure_dir(Path(args.outdir) / f"kerberos_{int(time.time())}")
    plan = kerberos_plan(args.domain)
    (out / "kerberos_plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf-8")
    (out / "README.md").write_text(
        f"""# CRTO Kerberos Template\n\n- 網域: {args.domain}\n\n檔案：\n- kerberos_plan.json — Kerberos 枚舉/票據檢視計畫\n\n注意：本模板僅供合規操作，不含 exploit。\n""",
        encoding="utf-8",
    )
    print(f"[+] 已輸出 Kerberos 模板至: {out}")


if __name__ == "__main__":
    main()


