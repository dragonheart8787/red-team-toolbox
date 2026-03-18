#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
授權範圍守衛 - 專案根目錄版本
供 crto_ai_assistant、all_in_one_menu 等直接 import
"""
import os
from pathlib import Path
from typing import Optional, Tuple

ROOT = Path(__file__).resolve().parent
SCOPE_FILE = ROOT / "scope.yaml"

try:
    import yaml
    HAS_YAML = True
except ImportError:
    HAS_YAML = False


def load_scope() -> Optional[dict]:
    """載入 scope.yaml"""
    if not SCOPE_FILE.exists() or not HAS_YAML:
        return None
    try:
        with open(SCOPE_FILE, "r", encoding="utf-8") as f:
            return yaml.safe_load(f)
    except Exception:
        return None


def get_mode() -> str:
    """取得當前模式：lab | research | pentest | none"""
    scope = load_scope()
    if not scope or "scope" not in scope:
        return "none"
    return scope.get("scope", {}).get("mode", "none")


def require_scope(action: str = "執行") -> Tuple[bool, str]:
    """檢查是否有授權範圍。返回 (是否允許, 訊息)"""
    if not SCOPE_FILE.exists():
        return False, f"未找到 scope.yaml，{action}已拒絕。請複製 scope.yaml.example 為 scope.yaml 並配置授權範圍。"
    scope = load_scope()
    if not scope or "scope" not in scope:
        return False, f"scope.yaml 格式錯誤，{action}已拒絕。"
    mode = scope.get("scope", {}).get("mode", "none")
    if mode == "none":
        return False, f"scope 模式為 none，{action}已拒絕。請在 scope.yaml 中設定 mode 為 lab/research/pentest。"
    return True, f"授權範圍已載入，mode={mode}"


def get_scope_message() -> str:
    """取得 scope 狀態訊息"""
    if not SCOPE_FILE.exists():
        return "⚠️ 未配置 scope.yaml - 僅 dry-run / read-only 模式"
    scope = load_scope()
    mode = "none" if not scope else scope.get("scope", {}).get("mode", "none")
    if mode == "none":
        return "⚠️ scope 模式為 none - 僅 dry-run / read-only 模式"
    return f"✓ 授權範圍已載入 (mode={mode})"


def is_high_risk_allowed() -> bool:
    """高風險操作是否允許"""
    return get_mode() in ("lab", "research", "pentest")
