#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AD 教育模組單元測試 - 使用 mock 資料，不連真實 AD
"""
import sys
import json
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))


def test_kerberos_event_parser():
    """Kerberos 事件解析器 - 解析 mock 日誌"""
    from src.ad_lab.kerberos_event_parser import parse_evtx_line, analyze_anomalies, EVENT_IDS

    assert 4624 in EVENT_IDS
    assert 4625 in EVENT_IDS
    assert 4768 in EVENT_IDS
    assert 4769 in EVENT_IDS

    # 模擬 XML 行
    line = '<Event><EventID>4624</EventID><Data>Logon</Data></Event>'
    parsed = parse_evtx_line(line)
    assert parsed is not None
    assert parsed["event_id"] == 4624
    assert "登入" in parsed["description"]

    # 異常分析
    events = [{"event_id": 4625}, {"event_id": 4625}] * 10  # 20 次登入失敗
    report = analyze_anomalies(events)
    assert report["total_events"] == 20
    assert report["by_type"].get(4625) == 20
    assert len(report["anomalies"]) >= 1


def test_gpo_audit():
    """GPO 稽核器 - 解析 mock XML"""
    from src.ad_lab.gpo_audit import parse_gpo_xml, WEAK_INDICATORS

    assert "password" in WEAK_INDICATORS

    with tempfile.NamedTemporaryFile(mode="w", suffix=".xml", delete=False) as f:
        f.write('<?xml version="1.0"?><root><Policy>alwaysinstallelevated</Policy></root>')
        fpath = Path(f.name)
    try:
        result = parse_gpo_xml(fpath)
        assert "parsed" in result
    finally:
        fpath.unlink(missing_ok=True)


def test_bloodhound_importer():
    """BloodHound 匯入器 - 解析 mock JSON"""
    from src.ad_lab.bloodhound_importer import load_bloodhound_json, analyze_nodes, run_import

    # Mock BloodHound JSON 格式
    mock_data = {
        "nodes": [
            {"labels": ["User"], "name": "user1@domain", "properties": {"highvalue": True}},
            {"labels": ["User"], "name": "user2@domain", "properties": {}},
            {"labels": ["Computer"], "name": "DC01"},
            {"labels": ["Group"], "name": "Domain Admins"},
        ],
        "edges": [{"source": 0, "target": 1}],
    }
    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        json.dump(mock_data, f)
        fpath = Path(f.name)
    try:
        data = load_bloodhound_json(fpath)
        assert data is not None
        report = analyze_nodes(data)
        assert report["users"] == 2
        assert report["computers"] == 1
        assert report["groups"] == 1
        assert len(report["high_value_targets"]) >= 1
        assert report["edges_count"] == 1

        out_path = fpath.parent / "bh_report.json"
        result = run_import(fpath, out_path)
        assert "users" in result
        assert result["users"] == 2
        out_path.unlink(missing_ok=True)
    finally:
        fpath.unlink(missing_ok=True)


def test_ldap_inventory_no_connection():
    """LDAP 盤點器 - 無連線時應優雅處理"""
    from src.ad_lab.ldap_inventory import run_inventory, HAS_LDAP3

    # 不實際連線，只測試模組可導入
    result = run_inventory("127.0.0.1", "dc=test,dc=local", output_dir=Path(tempfile.gettempdir()))
    assert "timestamp" in result
    assert "mode" in result
    assert result["mode"] == "read_only"
    if not HAS_LDAP3:
        assert "error" in result


if __name__ == "__main__":
    test_kerberos_event_parser()
    test_gpo_audit()
    test_bloodhound_importer()
    test_ldap_inventory_no_connection()
    print("✅ AD 教育模組全部通過")
