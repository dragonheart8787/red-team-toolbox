#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
逆向分析計畫模板（合規版）
- 內容：Ghidra headless 任務、字串/匯入/段落摘要、Frida hook 思路記錄位
"""

import json
import time
import argparse
from pathlib import Path


def ensure_dir(p: Path) -> Path:
    p.mkdir(parents=True, exist_ok=True)
    return p


def reverse_plan(binary_path: str) -> dict:
    return {
        "binary": binary_path,
        "ghidra_headless": [
            "analyzeHeadless /proj tmp -import BINARY -scriptPath ./scripts -postScript export_json.py",
        ],
        "summary": {
            "strings": "strings.json",
            "imports": "imports.json",
            "functions": "functions.json",
        },
        "observability_surface": [
            "檔案/註冊表/網路/進程注入/服務啟停",
            "加解密/解壓/反調試行為",
            "動態載入模組與可疑匯入"
        ],
        "frida_hooks_ideas": [
            "監控檔案/註冊表 API（CreateFileW/RegSetValueExW）",
            "監控 WinHTTP/WinInet 出站請求",
            "監控可疑加解密入口",
        ],
        "success_criteria": [
            "輸出函式列表與關鍵字串摘要",
            "標記 3 個可疑行為位置（以位址/模組記錄）",
            "完成 3 條 Frida 高層 Hook 設計"
        ],
        "evidence_plan": [
            {"name": "functions.json", "desc": "函式清單"},
            {"name": "imports.json", "desc": "匯入 API"},
            {"name": "strings.json", "desc": "字串摘要"}
        ],
        "notes": "僅於實驗室/授權樣本使用；不生成任何惡意負載。",
    }


def main():
    ap = argparse.ArgumentParser(description="逆向分析計畫模板（合規版）")
    ap.add_argument("--binary", required=True)
    ap.add_argument("--outdir", default="artifacts")
    args = ap.parse_args()

    out = ensure_dir(Path(args.outdir) / f"reverse_{int(time.time())}")
    plan = reverse_plan(args.binary)
    (out / "reverse_plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf-8")
    (out / "README.md").write_text(
        f"""# Reverse Analysis Template\n\n- 標的: {args.binary}\n\n檔案：\n- reverse_plan.json — Ghidra headless/摘要/Hook 思路\n\n注意：本模板僅供合規分析，不含任何惡意代碼。\n""",
        encoding="utf-8",
    )
    print(f"[+] 已輸出 Reverse 模板至: {out}")


if __name__ == "__main__":
    main()


