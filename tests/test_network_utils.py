#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
網路工具模組單元測試 - validate_ip, parse_network
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))


def test_validate_ip():
    """validate_ip 驗證"""
    from no_vm_scan import validate_ip, parse_network

    # 有效 IP
    assert validate_ip("192.168.56.101") is True
    assert validate_ip("0.0.0.0") is True
    assert validate_ip("255.255.255.255") is True
    assert validate_ip("127.0.0.1") is True

    # 無效 IP
    assert validate_ip("192.168.56.256") is False  # 超出範圍
    assert validate_ip("192.168.56") is False
    assert validate_ip("192.168.56.1.1") is False
    assert validate_ip("") is False
    assert validate_ip("abc.def.ghi.jkl") is False


def test_parse_network_cidr():
    """parse_network CIDR 格式"""
    from no_vm_scan import parse_network

    result = parse_network("192.168.56.0/24")
    assert result is not None
    assert result[0] == "192.168.56"
    assert result[1] == 0
    assert result[2] == 255


def test_parse_network_range():
    """parse_network 範圍格式"""
    from no_vm_scan import parse_network

    result = parse_network("192.168.56.100-120")
    assert result is not None
    assert result[0] == "192.168.56"
    assert result[1] == 100
    assert result[2] == 120


def test_parse_network_invalid():
    """parse_network 無效輸入"""
    from no_vm_scan import parse_network

    assert parse_network("invalid") is None
    assert parse_network("192.168.56.300-320") is None


def test_simple_manual_validate_ip():
    """simple_manual_test 的 validate_ip"""
    from simple_manual_test import validate_ip

    assert validate_ip("192.168.56.101") is True
    assert validate_ip("256.1.1.1") is False
    assert validate_ip("1.2.3.4") is True


if __name__ == "__main__":
    test_validate_ip()
    test_parse_network_cidr()
    test_parse_network_range()
    test_parse_network_invalid()
    test_simple_manual_validate_ip()
    print("✅ 全部通過")
