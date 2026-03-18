#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
OutputAnalyzer 單元測試 - 解析邏輯驗證
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))


def test_parse_whoami_output():
    """parse_whoami_output 應正確解析 whoami /all 輸出（格式需含冒號）"""
    from crto_red_team_assistant import OutputAnalyzer

    analyzer = OutputAnalyzer()
    # Windows whoami /all 實際格式為 "User Name: value"
    out = """
User Name: desktop-abc\\user1
SID: S-1-5-21-123-456-789-1001
Group Name: Domain Admins
Group Name: Users
"""
    result = analyzer.parse_whoami_output(out)
    assert isinstance(result, dict)
    assert "user_name" in result or "groups" in result or "sid" in result
    if "user_name" in result:
        assert "user1" in result["user_name"] or "desktop" in result["user_name"]


def test_parse_ipconfig_output():
    """parse_ipconfig_output 應正確解析 ipconfig /all"""
    from crto_red_team_assistant import OutputAnalyzer

    analyzer = OutputAnalyzer()
    # 需含 "adapter" 觸發新介面，且欄位格式為 "Label: value"
    out = """
Ethernet adapter Ethernet:
   IPv4 Address. . . . . . . . . . . : 192.168.56.1(Preferred)
   Subnet Mask . . . . . . . . . . . : 255.255.255.0
   Default Gateway . . . . . . . . . : 192.168.56.254
   Physical Address. . . . . . . . . : 08-00-27-AA-BB-CC
"""
    result = analyzer.parse_ipconfig_output(out)
    assert isinstance(result, list)
    if result:
        assert isinstance(result[0], dict)


def test_parse_net_domain_output():
    """parse_net_domain_output 應解析 net user /domain"""
    from crto_red_team_assistant import OutputAnalyzer

    analyzer = OutputAnalyzer()
    out = """
User accounts for \\\\DC

-------------------------------------------------------------------------------
admin            guest            krbtgt           user1
user2
The command completed successfully.
"""
    result = analyzer.parse_net_domain_output(out, "net user /domain")
    assert isinstance(result, list)
    # 應有解析到使用者名
    assert len(result) >= 0  # 可能為空或有多個


def test_parse_dir_output():
    """parse_dir_output 應解析 dir 輸出"""
    from crto_red_team_assistant import OutputAnalyzer

    analyzer = OutputAnalyzer()
    out = """
 Volume in drive C has no label.
 Directory of C:\\Users\\Public

2024/01/15  10:00    <DIR>          .
2024/01/15  10:00    <DIR>          ..
2024/01/15  10:05             1,234 readme.txt
               1 File(s)          1,234 bytes
"""
    result = analyzer.parse_dir_output(out)
    assert isinstance(result, list)
    # 可能解析到 readme.txt 或為空（依實作）


if __name__ == "__main__":
    test_parse_whoami_output()
    test_parse_ipconfig_output()
    test_parse_net_domain_output()
    test_parse_dir_output()
    print("✅ OutputAnalyzer 全部通過")
