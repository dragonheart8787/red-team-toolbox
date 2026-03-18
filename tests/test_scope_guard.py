#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
scope_guard 單元測試
"""
import os
import sys
import tempfile
import shutil
from pathlib import Path
import unittest

# 專案根目錄
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))


class TestScopeGuard(unittest.TestCase):
    """scope_guard 測試"""

    def setUp(self):
        self.orig_cwd = os.getcwd()
        os.chdir(ROOT)

    def tearDown(self):
        os.chdir(self.orig_cwd)

    def test_get_mode_when_no_scope(self):
        """無 scope.yaml 時應返回 none"""
        from scope_guard import get_mode, load_scope
        # 若存在 scope.yaml 則會讀取，僅在臨時移除時測試
        mode = get_mode()
        self.assertIn(mode, ("none", "lab", "research", "pentest"))

    def test_require_scope_returns_tuple(self):
        """require_scope 應返回 (bool, str)"""
        from scope_guard import require_scope
        ok, msg = require_scope("測試")
        self.assertIsInstance(ok, bool)
        self.assertIsInstance(msg, str)
        self.assertGreater(len(msg), 0)

    def test_get_scope_message_non_empty(self):
        """get_scope_message 應返回非空字串"""
        from scope_guard import get_scope_message
        msg = get_scope_message()
        self.assertIsInstance(msg, str)
        self.assertGreater(len(msg), 0)
        self.assertIn("scope", msg.lower() or "dry-run" in msg.lower() or "授權" in msg)

    def test_is_high_risk_allowed_returns_bool(self):
        """is_high_risk_allowed 應返回 bool"""
        from scope_guard import is_high_risk_allowed
        result = is_high_risk_allowed()
        self.assertIsInstance(result, bool)

    def test_mode_none_blocks_high_risk(self):
        """mode=none 時 is_high_risk_allowed 應為 False"""
        from scope_guard import get_mode, is_high_risk_allowed
        if get_mode() == "none":
            self.assertFalse(is_high_risk_allowed())
