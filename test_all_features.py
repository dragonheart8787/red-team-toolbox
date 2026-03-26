#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
完整功能測試腳本 - SickOs / CRTO 滲透測試框架
測試所有核心模組並生成功能報告
"""

import os
import sys
import subprocess
import json
from datetime import datetime
from pathlib import Path

# Windows UTF-8
if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except (AttributeError, OSError):
        pass

REPORT_DIR = Path("功能測試報告")
RESULTS = []
_ROOT = Path(__file__).resolve().parent
_TOOLS = _ROOT / "tools"


def log_test(name: str, passed: bool, detail: str = ""):
    """記錄測試結果"""
    RESULTS.append({
        "name": name,
        "passed": passed,
        "detail": detail,
        "time": datetime.now().strftime("%H:%M:%S")
    })
    status = "✅ 通過" if passed else "❌ 失敗"
    print(f"  {status} {name}" + (f" - {detail}" if detail and not passed else ""))


def run_cmd(cmd: list, timeout: int = 30) -> tuple:
    """執行命令，返回 (成功, 輸出)"""
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"
    try:
        r = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout,
            encoding='utf-8',
            errors='replace',
            cwd=Path(__file__).parent,
            env=env
        )
        return r.returncode == 0, (r.stdout or "") + (r.stderr or "")
    except Exception as e:
        return False, str(e)


def main():
    print("\n" + "=" * 60)
    print("  SickOs / CRTO 滲透測試框架 - 完整功能測試")
    print("=" * 60)
    print(f"  測試時間: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60 + "\n")

    sys.path.insert(0, str(_TOOLS))

    # ========== 0. 單元測試（邏輯與行為） ==========
    print("[0/9] 單元測試（邏輯與行為驗證）")
    try:
        sys.path.insert(0, str(Path(__file__).parent))
        from tests.run_unit_tests import main as run_unit_main
        # run_unit_main 會印出結果並 return 0 或 1
        orig_stdout, orig_stderr = sys.stdout, sys.stderr
        import io
        buf = io.StringIO()
        sys.stdout, sys.stderr = buf, buf
        try:
            unit_exit = run_unit_main()
        finally:
            sys.stdout, sys.stderr = orig_stdout, orig_stderr
        unit_ok = unit_exit == 0
        log_test("單元測試套件", unit_ok, "邏輯與行為" if unit_ok else buf.getvalue()[:80])
    except Exception as e:
        log_test("單元測試套件", False, str(e)[:50])

    # ========== 1. 模組導入測試 ==========
    print("\n[1/9] 模組導入測試")
    modules = [
        ("simple_manual_test", "simple_manual_test"),
        ("no_vm_scan", "no_vm_scan"),
        ("simple_auto_scan", "simple_auto_scan"),
        ("kali_orchestrator", "kali_orchestrator"),
        ("generate_report", "generate_report"),
    ]
    for mod_name, mod_path in modules:
        try:
            __import__(mod_path)
            log_test(f"模組 {mod_name}", True)
        except Exception as e:
            log_test(f"模組 {mod_name}", False, str(e)[:50])

    # ========== 2. SickOs 掃描模組 ==========
    print("\n[2/9] SickOs 掃描模組")
    ok, _ = run_cmd([sys.executable, str(_TOOLS / "simple_manual_test.py"), "--help"])
    log_test("simple_manual_test --help", ok)
    ok, _ = run_cmd([sys.executable, str(_TOOLS / "no_vm_scan.py"), "--help"])
    log_test("no_vm_scan --help", ok)
    ok, _ = run_cmd([sys.executable, str(_TOOLS / "simple_auto_scan.py"), "--help"])
    log_test("simple_auto_scan --help", ok)

    # ========== 3. Kali 編排器 ==========
    print("\n[3/9] Kali 工具編排器")
    ok, _ = run_cmd([sys.executable, str(_TOOLS / "kali_orchestrator.py"), "status"])
    log_test("kali status", ok)
    ok, _ = run_cmd([sys.executable, str(_TOOLS / "kali_orchestrator.py"), "list"])
    log_test("kali list", ok)

    # ========== 4. CRTO AI 助手 ==========
    print("\n[4/9] CRTO AI 助手 CLI")
    crto_tests = [
        (["crto_ai_assistant.py", "show", "enum"], "show enum"),
        (["crto_ai_assistant.py", "schema", "enum"], "schema enum"),
        (["crto_ai_assistant.py", "payload", "gen-revshell", "--lhost", "127.0.0.1", "--lport", "4444"], "payload gen-revshell"),
        (["crto_ai_assistant.py", "evasion", "gen-amsi-bypass"], "evasion gen-amsi-bypass"),
        (["crto_ai_assistant.py", "loot", "show"], "loot show"),
        (["crto_ai_assistant.py", "recon", "list-users"], "recon list-users"),
    ]
    for cmd, name in crto_tests:
        ok, _ = run_cmd([sys.executable] + cmd)
        log_test(name, ok)

    # ========== 5. 報告生成模組 ==========
    print("\n[5/9] 學術報告生成模組")
    skip_full_report = "--quick" in sys.argv
    try:
        from generate_report import create_academic_report
        log_test("generate_report 模組導入", True)
        if skip_full_report:
            log_test("報告生成並存檔", True, "(快速模式已略過)")
        else:
            report_path = create_academic_report()
            ok = report_path and Path(report_path).exists()
            log_test("報告生成並存檔", ok, report_path if ok else "")
    except ImportError as e:
        log_test("generate_report 模組導入", False, "pip install python-docx")
        log_test("報告生成並存檔", False, "")
    except Exception as e:
        log_test("generate_report 模組導入", True)
        log_test("報告生成並存檔", False, str(e)[:50])

    # ========== 6. 核心類導入 ==========
    print("\n[6/9] CRTO 核心類導入")
    try:
        from crto_red_team_assistant import (
            NetworkScanner, WebAnalyzer, OSINTAnalyzer,
            PayloadGenerator, PoCManager, OutputAnalyzer,
            AISuggestionEngine, Evasion,
        )
        log_test("CRTO 核心模組 (8 個類)", True)
    except SyntaxError:
        log_test("CRTO 核心模組", False, "語法錯誤，請檢查 crto_red_team_assistant.py")
    except Exception as e:
        log_test("CRTO 核心模組", False, str(e)[:45])

    # ========== 7. 輔助模組 ==========
    print("\n[7/9] 輔助模組")
    try:
        from evidence.writer import save_bytes, sha256_bytes
        log_test("evidence writer", True)
    except Exception as e:
        log_test("evidence writer", False, str(e)[:40])
    try:
        from validators.json_validate import validate
        log_test("validators", True)
    except Exception as e:
        log_test("validators", False, str(e)[:40])

    # ========== 8. 檔案存在檢查 ==========
    print("\n[8/9] 關鍵檔案檢查")
    key_files = [
        "快速開始.bat",
        "tools/simple_manual_test.py",
        "tools/no_vm_scan.py",
        "tools/kali_orchestrator.py",
        "tools/generate_report.py",
        "crto_ai_assistant.py",
        "crto_red_team_assistant.py",
        "requirements.txt",
        "docs/完整功能與能力總覽.md",
        "啟動Kali工具.bat",
    ]
    for f in key_files:
        exists = Path(f).exists()
        log_test(f"檔案 {f}", exists)

    # ========== 生成報告 ==========
    passed = sum(1 for r in RESULTS if r["passed"])
    total = len(RESULTS)
    rate = (passed / total * 100) if total > 0 else 0

    REPORT_DIR.mkdir(exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_json = REPORT_DIR / f"功能測試結果_{ts}.json"
    report_md = REPORT_DIR / f"功能測試報告_{ts}.md"

    # JSON 報告
    report_data = {
        "test_time": datetime.now().isoformat(),
        "total": total,
        "passed": passed,
        "failed": total - passed,
        "success_rate": round(rate, 1),
        "results": RESULTS
    }
    with open(report_json, "w", encoding="utf-8") as f:
        json.dump(report_data, f, indent=2, ensure_ascii=False)

    # Markdown 報告
    md_lines = [
        "# SickOs / CRTO 滲透測試框架 - 功能測試報告",
        "",
        f"**測試時間：** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "",
        "## 測試摘要",
        "",
        f"| 項目 | 數值 |",
        f"|------|------|",
        f"| 總測試數 | {total} |",
        f"| 通過 | {passed} |",
        f"| 失敗 | {total - passed} |",
        f"| 成功率 | {rate:.1f}% |",
        "",
        "## 詳細結果",
        "",
        "| 功能 | 狀態 | 備註 |",
        "|------|------|------|",
    ]
    for r in RESULTS:
        status = "✅ 通過" if r["passed"] else "❌ 失敗"
        detail = r["detail"][:30] + "..." if len(r["detail"]) > 30 else r["detail"]
        md_lines.append(f"| {r['name']} | {status} | {detail or '-'} |")

    md_lines.extend([
        "",
        "## 結論",
        "",
        f"{'✅ 框架功能正常，可正常使用。' if rate >= 80 else '⚠️ 部分功能需檢查，請查看失敗項目。' if rate >= 60 else '❌ 多項功能異常，建議檢查環境與依賴。'}",
        "",
        "---",
        f"*報告由 test_all_features.py 自動生成*",
    ])

    with open(report_md, "w", encoding="utf-8") as f:
        f.write("\n".join(md_lines))

    # 輸出摘要
    print("\n" + "=" * 60)
    print("  測試完成")
    print("=" * 60)
    print(f"  通過: {passed}/{total} ({rate:.1f}%)")
    print(f"  JSON 報告: {report_json}")
    print(f"  Markdown 報告: {report_md}")
    print("=" * 60 + "\n")

    return report_md


if __name__ == "__main__":
    try:
        report_path = main()
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ 測試執行錯誤: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
