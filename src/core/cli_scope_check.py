#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CLI 層級的 scope 檢查 - 供 crto_ai_assistant 等入口使用
高風險命令執行前呼叫 check_high_risk_allowed()
"""
import sys
from pathlib import Path

# 確保 src 在 path 中
ROOT = Path(__file__).resolve().parent.parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

try:
    from src.core.scope_guard import get_mode, get_scope_message, require_scope
except ImportError:
    from scope_guard import get_mode, get_scope_message, require_scope  # fallback

HIGH_RISK_COMMANDS = {"payload", "evasion", "persist", "lateral", "loot", "creds", "kerberos", "privesc", "listen", "exploit"}


def check_high_risk_allowed(cmd: str) -> tuple[bool, str]:
    """
    檢查高風險命令是否允許執行。
    返回 (允許, 訊息)
    """
    if cmd not in HIGH_RISK_COMMANDS:
        return True, ""
    ok, msg = require_scope(f"高風險命令 {cmd}")
    return ok, msg


def print_scope_status():
    """印出當前 scope 狀態，供啟動時顯示"""
    from src.core.scope_guard import get_scope_message
    print(get_scope_message())
