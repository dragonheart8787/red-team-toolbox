#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
執行所有單元測試 - 不只測 CLI 能不能跑，而是測邏輯與行為
"""
import sys
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

# 測試模組列表（可獨立執行，回傳 0 為通過）
TEST_MODULES = [
    "tests.test_scope_guard",
    "tests.test_network_utils",
    "tests.test_output_analyzer",
    "tests.test_evidence_chain",
    "tests.test_ad_lab",
]
# 上述模組中，用 python 直接執行（含 assert）的：其餘用 unittest


def run_unittest(module: str) -> tuple:
    """用 unittest 執行單一模組"""
    try:
        r = subprocess.run(
            [sys.executable, "-m", "unittest", module, "-v"],
            capture_output=True,
            text=True,
            timeout=60,
            cwd=ROOT,
            env={**dict(__import__("os").environ), "PYTHONPATH": str(ROOT), "PYTHONIOENCODING": "utf-8"},
            encoding="utf-8",
            errors="replace",
        )
        out = (r.stdout or "") + (r.stderr or "")
        return r.returncode == 0, out
    except Exception as e:
        return False, str(e)


def run_script(module_path: str) -> tuple:
    """直接執行測試腳本（含 if __name__ == __main__）"""
    path = ROOT / (module_path.replace(".", "/") + ".py")
    if not path.exists():
        return False, f"檔案不存在: {path}"
    try:
        r = subprocess.run(
            [sys.executable, str(path)],
            capture_output=True,
            text=True,
            timeout=30,
            cwd=ROOT,
            env={**dict(__import__("os").environ), "PYTHONPATH": str(ROOT), "PYTHONIOENCODING": "utf-8"},
            encoding="utf-8",
            errors="replace",
        )
        out = (r.stdout or "") + (r.stderr or "")
        return r.returncode == 0, out
    except Exception as e:
        return False, str(e)


def main():
    print("\n" + "=" * 60)
    print("  單元測試 - 邏輯與行為驗證")
    print("=" * 60 + "\n")

    results = []
    script_tests = ("tests.test_network_utils", "tests.test_evidence_chain", "tests.test_ad_lab", "tests.test_output_analyzer")
    for mod in TEST_MODULES:
        if mod in script_tests:
            ok, out = run_script(mod)
        else:
            ok, out = run_unittest(mod)
        results.append((mod, ok, out))
        status = "✅" if ok else "❌"
        print(f"  {status} {mod}")
        if not ok and out:
            for line in out.strip().split("\n")[-5:]:
                print(f"      {line}")

    passed = sum(1 for _, ok, _ in results if ok)
    total = len(results)
    print("\n" + "=" * 60)
    print(f"  單元測試: {passed}/{total} 通過")
    print("=" * 60 + "\n")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())
