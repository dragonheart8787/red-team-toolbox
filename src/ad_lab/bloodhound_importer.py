#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
BloodHound 匯入分析器 - 教育用
不做攻擊，只讀取 BloodHound 匯出的 JSON，分析權限關係與風險節點。
"""
import json
from pathlib import Path
from typing import Dict, Any, List, Optional
from datetime import datetime


def load_bloodhound_json(path: Path) -> Optional[Dict[str, Any]]:
    """載入 BloodHound 匯出的 JSON"""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def analyze_nodes(data: Dict[str, Any]) -> Dict[str, Any]:
    """分析節點：使用者、電腦、群組數量與高風險指標"""
    report = {
        "users": 0,
        "computers": 0,
        "groups": 0,
        "high_value_targets": [],
        "risk_indicators": [],
    }
    if "nodes" in data:
        for node in data.get("nodes", []):
            labels = node.get("labels", [])
            if "User" in labels:
                report["users"] += 1
                if node.get("properties", {}).get("highvalue"):
                    report["high_value_targets"].append(node.get("name", ""))
            elif "Computer" in labels:
                report["computers"] += 1
            elif "Group" in labels:
                report["groups"] += 1
    if "edges" in data:
        report["edges_count"] = len(data["edges"])
    return report


def run_import(bh_json_path: Path, output_path: Optional[Path] = None) -> Dict[str, Any]:
    """匯入並分析 BloodHound JSON"""
    data = load_bloodhound_json(bh_json_path)
    if not data:
        return {"error": "無法載入 BloodHound JSON", "timestamp": datetime.now().isoformat()}
    report = analyze_nodes(data)
    report["timestamp"] = datetime.now().isoformat()
    report["source_file"] = str(bh_json_path)
    if output_path:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
        report["output_file"] = str(output_path)
    return report
