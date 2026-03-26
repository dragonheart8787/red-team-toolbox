#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""一次性：建立目錄、搬移檔案、簡體轉繁體（臺灣）。"""
from __future__ import annotations

import os
import re
import shutil
from pathlib import Path

try:
    from opencc import OpenCC
except ImportError:
    OpenCC = None

ROOT = Path(__file__).resolve().parent.parent

# 根目錄保留的 .bat（其餘移至 launchers/）
KEEP_BATS = {
    "一鍵使用全部功能.bat",
    "install.bat",
    "啟動Kali工具.bat",
    "測試全部功能.bat",
    "快速開始.bat",  # 由 快速開始.bat 更名
}

# 移至 tools/ 的掃描／報告腳本
MOVE_TO_TOOLS = [
    "simple_manual_test.py",
    "no_vm_scan.py",
    "simple_auto_scan.py",
    "kali_orchestrator.py",
    "generate_report.py",
]


def ensure_dirs():
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs" / "notes").mkdir(exist_ok=True)
    (ROOT / "launchers").mkdir(exist_ok=True)
    (ROOT / "tools").mkdir(exist_ok=True)


def move_tools():
    for name in MOVE_TO_TOOLS:
        src = ROOT / name
        dst = ROOT / "tools" / name
        if src.exists() and not dst.exists():
            shutil.move(str(src), str(dst))
            print("tools ok")


def rename_quickstart_bat():
    old = ROOT / "快速開始.bat"
    new = ROOT / "快速開始.bat"
    if old.exists() and not new.exists():
        shutil.move(str(old), str(new))
        print("renamed quickstart bat")


def move_markdown():
    for p in ROOT.iterdir():
        if not p.is_file() or p.suffix.lower() != ".md":
            continue
        if p.name == "README.md":
            continue
        dst = ROOT / "docs" / p.name
        if dst.exists():
            dst = ROOT / "docs" / f"_{p.name}"
        shutil.move(str(p), str(dst))
        print("docs moved")


def move_bats():
    for p in ROOT.iterdir():
        if not p.is_file() or p.suffix.lower() != ".bat":
            continue
        if p.name in KEEP_BATS:
            continue
        dst = ROOT / "launchers" / p.name
        if dst.exists():
            dst = ROOT / "launchers" / f"_{p.name}"
        shutil.move(str(p), str(dst))
        print("launcher moved")


def move_root_txt():
    keep_txt = {"requirements.txt", "requirements_clean.txt"}
    for p in ROOT.iterdir():
        if not p.is_file() or p.suffix.lower() != ".txt":
            continue
        if p.name in keep_txt:
            continue
        dst = ROOT / "docs" / "notes" / p.name
        if dst.exists():
            dst = ROOT / "docs" / "notes" / f"_{p.name}"
        shutil.move(str(p), str(dst))
        print("note moved")


def s2t_tw(text: str) -> str:
    if OpenCC is None:
        return text
    cc = OpenCC("s2tw")
    return cc.convert(text)


SKIP_CONVERT = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".exe", ".db", ".docx", ".pdf"}


def convert_file(path: Path) -> bool:
    suf = path.suffix.lower()
    if suf in SKIP_CONVERT:
        return False
    if suf not in {".py", ".md", ".bat", ".cmd", ".txt", ".sh", ".yml", ".yaml", ".json"}:
        return False
    try:
        raw = path.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        return False
    if OpenCC is None:
        return False
    new = s2t_tw(raw)
    if new != raw:
        path.write_text(new, encoding="utf-8")
        return True
    return False


def convert_tree(rel: str):
    base = ROOT / rel
    if not base.is_dir():
        return
    n = 0
    for path in base.rglob("*"):
        if path.is_file() and convert_file(path):
            n += 1
    print(f"[OpenCC] {rel}: {n} files updated")


def main():
    ensure_dirs()
    rename_quickstart_bat()
    move_tools()
    move_markdown()
    move_bats()
    move_root_txt()
    if OpenCC:
        convert_tree("tools")
        convert_tree("docs")
        convert_tree("scripts")
        for name in ("README.md", "scope_guard.py", "all_in_one_menu.py", "test_all_features.py"):
            p = ROOT / name
            if p.exists():
                convert_file(p)
        # crto 入口
        for name in ("crto_ai_assistant.py", "crto_red_team_assistant.py"):
            p = ROOT / name
            if p.exists():
                convert_file(p)
        print("OpenCC conversion done.")
    else:
        print("opencc not installed, skip conversion")


if __name__ == "__main__":
    main()
