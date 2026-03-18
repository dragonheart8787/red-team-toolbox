#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
全域設定 - 預設 dry-run / simulation / read-only
"""
from pathlib import Path
from .scope_guard import get_mode, enforce_dry_run

ROOT = Path(__file__).resolve().parent.parent.parent

# 預設執行模式
DEFAULT_DRY_RUN = True
DEFAULT_SIMULATION = True
DEFAULT_READ_ONLY = True

# 高風險模組必須在 lab/research 模式下才能執行
HIGH_RISK_MODULES = [
    "payload", "evasion", "persist", "lateral", "loot",
    "creds", "kerberos", "privesc", "listen", "exploit"
]


def get_effective_mode() -> dict:
    """取得實際生效的執行模式"""
    mode = get_mode()
    dry_run = DEFAULT_DRY_RUN
    simulation = DEFAULT_SIMULATION
    read_only = DEFAULT_READ_ONLY
    if mode in ("lab", "research", "pentest"):
        dry_run = False
        simulation = False
        read_only = False
    return {
        "dry_run": dry_run,
        "simulation": simulation,
        "read_only": read_only,
        "scope_mode": mode,
    }


def is_high_risk_allowed() -> bool:
    """高風險操作是否允許"""
    return get_mode() in ("lab", "research", "pentest")
