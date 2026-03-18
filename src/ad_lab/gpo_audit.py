#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GPO 稽核器 - 教育用
比對群組原則設定，找出弱設定、過寬權限、可疑登入腳本。
僅讀取與分析，不做修改。
"""
import json
from pathlib import Path
from typing import List, Dict, Any, Optional
from datetime import datetime

# 常見弱設定關鍵字
WEAK_INDICATORS = [
    "password", "nopassword", "blank", "autologon",
    "alwaysinstallelevated", "unquoted", "script",
]


def parse_gpo_xml(xml_path: Path) -> Dict[str, Any]:
    """解析 GPO 匯出 XML（簡化版）"""
    try:
        import xml.etree.ElementTree as ET
        tree = ET.parse(xml_path)
        root = tree.getroot()
        policies = []
        for elem in root.iter():
            if elem.text and any(k in elem.text.lower() for k in WEAK_INDICATORS):
                policies.append({
                    "path": elem.tag,
                    "value_preview": elem.text[:100] if elem.text else "",
                })
        return {"policies": policies, "parsed": True}
    except Exception as e:
        return {"error": str(e), "parsed": False}


def audit_gpo_dir(gpo_dir: Path) -> Dict[str, Any]:
    """稽核 GPO 目錄下的設定檔"""
    report = {
        "timestamp": datetime.now().isoformat(),
        "gpo_dir": str(gpo_dir),
        "findings": [],
        "file_count": 0,
    }
    if not gpo_dir.exists():
        report["error"] = "目錄不存在"
        return report
    for f in gpo_dir.rglob("*.xml"):
        report["file_count"] += 1
        parsed = parse_gpo_xml(f)
        if parsed.get("policies"):
            report["findings"].append({
                "file": str(f),
                "policies": parsed["policies"],
            })
    return report


def run_audit(gpo_path: Path, output_path: Optional[Path] = None) -> Dict[str, Any]:
    """執行 GPO 稽核"""
    if gpo_path.is_dir():
        report = audit_gpo_dir(gpo_path)
    else:
        report = {"timestamp": datetime.now().isoformat(), **parse_gpo_xml(gpo_path)}
    if output_path:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
        report["output_file"] = str(output_path)
    return report
