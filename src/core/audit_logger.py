#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
稽核日誌 - 記錄每次執行的元資料
"""
import json
import hashlib
from pathlib import Path
from datetime import datetime
from typing import Optional, Any

ROOT = Path(__file__).resolve().parent.parent.parent
AUDIT_DIR = ROOT / "audit_logs"
AUDIT_DIR.mkdir(exist_ok=True)


def sha256_file(path: Path) -> str:
    """計算檔案 SHA256"""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()


def log_run(
    action: str,
    target: Optional[str] = None,
    scope_mode: str = "none",
    tool_version: str = "",
    output_files: Optional[list] = None,
    extra: Optional[dict] = None,
) -> Path:
    """
    記錄執行元資料到 run_metadata.json
    返回寫入的檔案路徑
    """
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    meta = {
        "timestamp": datetime.now().isoformat(),
        "action": action,
        "target": target,
        "scope_mode": scope_mode,
        "tool_version": tool_version,
        "output_files": output_files or [],
        "extra": extra or {},
    }
    # 為 output_files 計算 SHA256
    if output_files:
        meta["file_hashes"] = {}
        for f in output_files:
            p = Path(f)
            if p.exists():
                meta["file_hashes"][str(p)] = sha256_file(p)
    fpath = AUDIT_DIR / f"run_metadata_{ts}.json"
    with open(fpath, "w", encoding="utf-8") as f:
        json.dump(meta, f, indent=2, ensure_ascii=False)
    return fpath
