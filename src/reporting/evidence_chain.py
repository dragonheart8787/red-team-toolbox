#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
證據鏈 - 可驗證性強化
- run_metadata.json：時間、目標、scope、工具版本、hash、執行者
- 所有輸出檔 SHA256
- 合法授權與學習用途聲明
- 模組 confidence score
"""
import hashlib
import json
from pathlib import Path
from datetime import datetime
from typing import Optional, List, Dict, Any

ROOT = Path(__file__).resolve().parent.parent.parent
AUDIT_DIR = ROOT / "audit_logs"
AUDIT_DIR.mkdir(exist_ok=True)

LEGAL_STATEMENT = """
本報告及相關輸出僅供合法授權環境下的攻防學習與研究使用。
使用者須確保已取得目標系統之明確授權，並遵守相關法律法規。
禁止將本框架用於未經授權的系統攻擊。
"""


def sha256_file(path: Path) -> str:
    """計算檔案 SHA256"""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()


def generate_run_metadata(
    action: str,
    target: Optional[str] = None,
    scope_mode: str = "none",
    tool_version: str = "1.0",
    operator: str = "",
    output_files: Optional[List[Path]] = None,
    extra: Optional[Dict[str, Any]] = None,
) -> Path:
    """生成 run_metadata.json"""
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    meta = {
        "timestamp": datetime.now().isoformat(),
        "action": action,
        "target": target,
        "scope_mode": scope_mode,
        "tool_version": tool_version,
        "operator": operator,
        "legal_statement": LEGAL_STATEMENT.strip(),
        "output_files": [str(p) for p in (output_files or [])],
        "file_hashes": {},
        "extra": extra or {},
    }
    for p in (output_files or []):
        if isinstance(p, str):
            p = Path(p)
        if p.exists():
            meta["file_hashes"][str(p)] = sha256_file(p)
    fpath = AUDIT_DIR / f"run_metadata_{ts}.json"
    with open(fpath, "w", encoding="utf-8") as f:
        json.dump(meta, f, indent=2, ensure_ascii=False)
    return fpath


def get_legal_statement() -> str:
    """取得合法授權聲明，供報告內自動插入"""
    return LEGAL_STATEMENT.strip()


def confidence_score(module: str) -> float:
    """各模組信心分數 (0-1)，供報告參考"""
    scores = {
        "host_discovery": 0.9,
        "port_scan": 0.9,
        "web_enum": 0.85,
        "osint": 0.8,
        "ldap_inventory": 0.85,
        "kerberos_event_parser": 0.75,
        "gpo_audit": 0.8,
        "bloodhound_importer": 0.9,
        "json_reporter": 0.95,
        "docx_reporter": 0.95,
    }
    return scores.get(module, 0.7)
