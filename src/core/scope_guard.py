#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
授權範圍守衛 - Scope Guard
在未取得合法授權範圍前，禁止執行高風險操作。
預設模式：dry-run / simulation / read-only
"""
import os
import sys
from pathlib import Path
from typing import Optional, List, Tuple
import yaml

# 專案根目錄
ROOT = Path(__file__).resolve().parents[2]
SCOPE_FILE = ROOT / "scope.yaml"
SCOPE_EXAMPLE = ROOT / "scope.yaml.example"


def load_scope() -> Optional[dict]:
    """載入 scope.yaml，若不存在則返回 None"""
    if not SCOPE_FILE.exists():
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


def is_target_in_scope(target: str) -> bool:
    """檢查目標是否在授權範圍內"""
    scope = load_scope()
    if not scope or "scope" not in scope:
        return False
    mode = scope.get("scope", {}).get("mode", "none")
    if mode == "none":
        return False
    targets = scope.get("scope", {}).get("targets", [])
    # 簡化檢查：比對前綴或精確匹配
    for t in targets:
        if target.startswith(t.replace("/24", ".").rsplit(".", 1)[0] + "."):
            return True
        if target == t or target in t:
            return True
    return False


def require_scope(action: str = "執行") -> Tuple[bool, str]:
    """
    檢查是否有授權範圍。
    返回 (是否允許, 訊息)
    """
    scope = load_scope()
    if not SCOPE_FILE.exists():
        return False, f"未找到 scope.yaml，{action}已拒絕。請複製 scope.yaml.example 為 scope.yaml 並配置授權範圍。"
    if not scope or "scope" not in scope:
        return False, f"scope.yaml 格式錯誤，{action}已拒絕。"
    mode = scope.get("scope", {}).get("mode", "none")
    if mode == "none":
        return False, f"scope 模式為 none，{action}已拒絕。請在 scope.yaml 中設定 mode 為 lab/research/pentest。"
    return True, f"授權範圍已載入，mode={mode}"


def enforce_dry_run() -> bool:
    """預設是否強制 dry-run（無 scope 時為 True）"""
    return get_mode() == "none"


def get_scope_message() -> str:
    """取得 scope 狀態訊息，用於啟動時顯示"""
    if not SCOPE_FILE.exists():
        return "⚠️ 未配置 scope.yaml - 僅 dry-run / read-only 模式"
    scope = load_scope()
    mode = "none" if not scope else scope.get("scope", {}).get("mode", "none")
    if mode == "none":
        return "⚠️ scope 模式為 none - 僅 dry-run / read-only 模式"
    return f"✓ 授權範圍已載入 (mode={mode})"
