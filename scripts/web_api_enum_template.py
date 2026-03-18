#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Web API 枚舉/測試模板（合規版）
- 內容：OpenAPI/Swagger 探測、常見端點/參數、速率與抖動建議
"""

import json
import time
import argparse
from pathlib import Path


def ensure_dir(p: Path) -> Path:
    p.mkdir(parents=True, exist_ok=True)
    return p


def api_plan(base_url: str) -> dict:
    return {
        "base_url": base_url,
        "discovery": [
            "curl -skS BASE/.well-known/openapi.json",
            "curl -skS BASE/swagger.json",
            "curl -skS BASE/v2/api-docs",
        ],
        "enum": [
            "ffuf -w params.txt -u BASE/api/FUZZ -fc 404 -t 50",
            "ffuf -w resources.txt -u BASE/FUZZ -fc 404 -t 50",
        ],
        "cases": {
            "auth": [
                "是否存在未驗證端點",
                "弱 JWT/Session 配置（僅檢查解碼/過期）",
                "CORS 設定檢視（僅讀取）"
            ],
            "input": [
                "必填參數/型別邊界",
                "狀態碼矩陣（2xx/3xx/4xx/5xx）",
                "速率限制行為（僅觀測）"
            ]
        },
        "rate": {"rps": 10, "burst": 20, "jitter": "10-30%"},
        "success_criteria": [
            "列出 ≥15 個 API 端點與方法",
            "完成常見參數與回應碼矩陣",
            "輸出速率/限流觀測報告"
        ],
        "evidence_plan": [
            {"name": "openapi_raw.json", "desc": "OpenAPI 原始回應（若有）"},
            {"name": "enum_top.json", "desc": "枚舉摘要"}
        ],
        "notes": "替換 BASE；僅做枚舉與測試，不含 exploit。",
    }


def main():
    ap = argparse.ArgumentParser(description="Web API 枚舉/測試模板（合規版）")
    ap.add_argument("--base", required=True)
    ap.add_argument("--outdir", default="artifacts")
    args = ap.parse_args()

    out = ensure_dir(Path(args.outdir) / f"api_{int(time.time())}")
    plan = api_plan(args.base)
    (out / "api_plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf-8")
    (out / "README.md").write_text(
        f"""# Web API Enum Template\n\n- 基底 URL: {args.base}\n\n檔案：\n- api_plan.json — 探測/枚舉/速率建議\n\n注意：本模板僅供合規枚舉，不含 exploit。\n""",
        encoding="utf-8",
    )
    print(f"[+] 已輸出 API 模板至: {out}")


if __name__ == "__main__":
    main()


