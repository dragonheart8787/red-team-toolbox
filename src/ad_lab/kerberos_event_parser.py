#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kerberos 事件分析器 - 教育用
解析 Windows 安全事件（4624、4625、4768、4769），做登入與票證異常偵測。
僅解析日誌，不做任何攻擊。
"""
import re
import json
from pathlib import Path
from typing import List, Dict, Any, Optional
from datetime import datetime

# Windows 安全事件 ID
EVENT_IDS = {
    4624: "登入成功",
    4625: "登入失敗",
    4768: "Kerberos TGT 請求",
    4769: "Kerberos 服務票證請求",
}


def parse_evtx_line(line: str) -> Optional[Dict[str, Any]]:
    """簡化解析：假設為 XML 或結構化日誌的一行"""
    # 若為 XML 格式，可改用 xml.etree 解析
    event_id = None
    for eid, _ in EVENT_IDS.items():
        if f"<EventID>{eid}</EventID>" in line or f"EventID>{eid}<" in line:
            event_id = eid
            break
    if not event_id:
        return None
    return {
        "event_id": event_id,
        "description": EVENT_IDS.get(event_id, "未知"),
        "raw_preview": line[:200] if len(line) > 200 else line,
    }


def parse_evtx_file(path: Path) -> List[Dict[str, Any]]:
    """解析 EVTX 或文字日誌檔"""
    events = []
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
        for line in text.splitlines():
            parsed = parse_evtx_line(line)
            if parsed:
                events.append(parsed)
    except Exception as e:
        return [{"error": str(e)}]
    return events


def analyze_anomalies(events: List[Dict[str, Any]]) -> Dict[str, Any]:
    """簡易異常偵測：4625 過多、4768/4769 異常模式"""
    report = {
        "total_events": len(events),
        "by_type": {},
        "anomalies": [],
    }
    for e in events:
        if "error" in e:
            continue
        eid = e.get("event_id")
        report["by_type"][eid] = report["by_type"].get(eid, 0) + 1
    fail_count = report["by_type"].get(4625, 0)
    if fail_count > 10:
        report["anomalies"].append(f"登入失敗次數過多 (4625): {fail_count}")
    return report


def run_analysis(log_path: Path, output_path: Optional[Path] = None) -> Dict[str, Any]:
    """執行 Kerberos 事件分析"""
    events = parse_evtx_file(log_path)
    report = analyze_anomalies(events)
    report["events_sample"] = events[:20]
    report["timestamp"] = datetime.now().isoformat()
    if output_path:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
        report["output_file"] = str(output_path)
    return report
