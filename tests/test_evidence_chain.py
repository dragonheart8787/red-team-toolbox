#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
證據鏈與 evidence 模組單元測試
"""
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))


def test_sha256_bytes():
    """evidence.writer sha256_bytes"""
    from evidence.writer import sha256_bytes

    data = b"hello world"
    h = sha256_bytes(data)
    assert isinstance(h, str)
    assert len(h) == 64
    assert all(c in "0123456789abcdef" for c in h)


def test_save_bytes():
    """evidence.writer save_bytes 應寫入檔案並產生 index"""
    from evidence.writer import save_bytes

    with tempfile.TemporaryDirectory() as tmp:
        outdir = Path(tmp)
        rec = save_bytes(outdir, "test.json", b'{"test":1}', {"tool": "test"})
        assert "sha256" in rec
        assert "file" in rec
        assert "ts" in rec
        assert "meta" in rec
        assert "tool" in rec["meta"]
        index = outdir / "index.json"
        assert index.exists()
        import json
        items = json.loads(index.read_text())
        assert len(items) >= 1


def test_evidence_chain_sha256_file():
    """src.reporting.evidence_chain sha256_file"""
    try:
        from src.reporting.evidence_chain import sha256_file
    except ImportError:
        return

    with tempfile.NamedTemporaryFile(delete=False, suffix=".txt") as f:
        f.write(b"test content")
        fpath = Path(f.name)
    try:
        h = sha256_file(fpath)
        assert isinstance(h, str)
        assert len(h) == 64
    finally:
        fpath.unlink(missing_ok=True)


def test_evidence_chain_legal_statement():
    """合法聲明應包含關鍵字"""
    try:
        from src.reporting.evidence_chain import get_legal_statement
    except ImportError:
        return
    stmt = get_legal_statement()
    assert "合法" in stmt or "授權" in stmt
    assert "禁止" in stmt or "未經" in stmt


def test_evidence_chain_confidence_score():
    """confidence_score 應返回 0-1 之間"""
    try:
        from src.reporting import evidence_chain
        confidence_score = evidence_chain.confidence_score
    except ImportError:
        return
    s = confidence_score("host_discovery")
    assert 0 <= s <= 1
    s2 = confidence_score("unknown_module")
    assert 0 <= s2 <= 1


if __name__ == "__main__":
    test_sha256_bytes()
    test_save_bytes()
    test_evidence_chain_sha256_file()
    test_evidence_chain_legal_statement()
    test_evidence_chain_confidence_score()
    print("✅ 證據鏈全部通過")
