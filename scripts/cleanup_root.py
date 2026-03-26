#!/usr/bin/env python3
"""
根目錄整理腳本
1. 將根目錄多餘 .py / .sh 移至 tools/ 或 scripts/
2. 刪除不需要的垃圾檔案
3. 簡體→繁體轉換（檔名與內容）
"""
import subprocess
import sys
import os
import shutil
from pathlib import Path

ROOT = Path(__file__).parent.parent

# ── 需要轉換的簡體→繁體字對照（常見字） ──────────────────────────
S2T_MAP = {
    "检测": "檢測", "虚拟": "虛擬", "测试": "測試", "环境": "環境",
    "管理": "管理", "访问": "訪問", "靶机": "靶機", "下载": "下載",
    "启动": "啟動", "开始": "開始", "处理": "處理", "运行": "運行",
    "获取": "獲取", "设置": "設置", "配置": "配置", "输出": "輸出",
    "输入": "輸入", "连接": "連接", "网络": "網路", "系统": "系統",
    "文件": "文件", "报告": "報告", "功能": "功能", "完成": "完成",
    "安装": "安裝", "框架": "框架", "模块": "模組", "扫描": "掃描",
    "目标": "目標", "发现": "發現", "分析": "分析", "执行": "執行",
    "自动": "自動", "信息": "資訊", "漏洞": "漏洞", "攻击": "攻擊",
    "渗透": "滲透", "工具": "工具", "脚本": "腳本", "项目": "專案",
    "总结": "總結", "报错": "報錯", "错误": "錯誤", "警告": "警告",
    "成功": "成功", "失败": "失敗", "级别": "級別", "高级": "高級",
    "基础": "基礎", "进阶": "進階", "终极": "終極", "演示": "演示",
    "合法": "合法", "实现": "實現", "专业": "專業", "完整": "完整",
}

def s2t_str(text: str) -> str:
    """簡體→繁體（字串）"""
    for s, t in S2T_MAP.items():
        text = text.replace(s, t)
    return text

def s2t_file_content(path: Path) -> bool:
    """轉換檔案內容，回傳是否有變動"""
    try:
        orig = path.read_text(encoding="utf-8", errors="ignore")
        new  = s2t_str(orig)
        if new != orig:
            path.write_text(new, encoding="utf-8")
            return True
    except Exception:
        pass
    return False

def git(args, cwd=ROOT):
    result = subprocess.run(["git"] + args, cwd=cwd, capture_output=True)
    if result.returncode != 0 and result.stderr:
        msg = result.stderr.decode("utf-8", errors="replace").strip()[:120]
        print(f"  [warn] git {' '.join(str(a) for a in args)}: {msg}".encode("utf-8", errors="replace").decode("ascii", errors="replace"))
    return result.returncode == 0

def git_mv(src: Path, dst: Path):
    """使用 git mv 搬移，並在目的地已存在時先刪除再處理"""
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists():
        print(f"  [skip] 目的地已存在: {dst.name}")
        return False
    ok = git(["mv", str(src.relative_to(ROOT)), str(dst.relative_to(ROOT))])
    return ok

def rm_untracked(path: Path):
    """刪除未追蹤檔案"""
    if path.exists():
        path.unlink()
        print(f"  [del] {path.name}")

def git_rm(path: Path):
    """git rm 刪除已追蹤檔案"""
    ok = git(["rm", "-f", str(path.relative_to(ROOT))])
    if ok:
        print(f"  [rm] {path.name}")

# ── 根目錄保留清單 ─────────────────────────────────────────────────
KEEP_ROOT_PY = {
    "all_in_one_menu.py",
    "crto_ai_assistant.py",
    "crto_red_team_assistant.py",
    "test_all_features.py",
    "scope_guard.py",
}
KEEP_ROOT_BAT = {
    "一鍵使用全部功能.bat",
    "啟動Kali工具.bat",
    "測試全部功能.bat",
    "快速開始.bat",
    "install.bat",
}
KEEP_ROOT_OTHER = {
    ".gitignore", "README.md", "requirements.txt", "requirements_clean.txt",
    "scope.yaml", "scope.yaml.example", "docker-compose.kali.yml",
    "install.sh", "install_and_generate.cmd", "python",
}

# ── 要刪除的垃圾檔案 ────────────────────────────────────────────────
DELETE_FILES = [
    "test_binary.exe",
    "run_check.cmd",
    "SickOs_测试框架技术报告_20251020_002815.docx",
    "SickOs_測試框架技術報告_20251020_002815.docx",
]

# ── 簡體檔名→繁體對照（根目錄） ──────────────────────────────────────
RENAME_MAP = {
    "⚡检测虚拟机.py":       "⚡檢測虛擬機.py",
    "一键测试.py":           "一鍵測試.py",
    "快速检测.py":           "快速檢測.py",
    "快速访问靶机下载.py":   "快速訪問靶機下載.py",
    "高级测试环境安装器.py": "高級測試環境安裝器.py",
    "🎓合法测试环境管理器.py":"🎓合法測試環境管理器.py",
    "🚀立即开始测试.py":     "🚀立即開始測試.py",
    "🤖完全自动测试.py":     "🤖完全自動測試.py",
}

def main():
    print("=" * 60)
    print("  根目錄整理腳本")
    print("=" * 60)

    # ── Step 1: 刪除垃圾檔案 ─────────────────────────────────────
    print("\n[1] 刪除垃圾檔案")
    for name in DELETE_FILES:
        p = ROOT / name
        if p.exists():
            # 先嘗試 git rm
            if git(["ls-files", "--error-unmatch", str(p.relative_to(ROOT))]):
                git_rm(p)
            else:
                rm_untracked(p)

    # ── Step 2: 簡體檔名改繁體（先 rename 再移動） ───────────────
    print("\n[2] 簡體檔名→繁體")
    for simp, trad in RENAME_MAP.items():
        src = ROOT / simp
        dst = ROOT / trad
        if src.exists() and not dst.exists():
            ok = git(["mv", str(src.relative_to(ROOT)), str(dst.relative_to(ROOT))])
            if ok:
                print(f"  [rename] {simp} → {trad}")

    # ── Step 3: 移動根目錄多餘 .py 到 tools/ ──────────────────────
    print("\n[3] 移動 .py → tools/")
    tools = ROOT / "tools"
    tools.mkdir(exist_ok=True)
    for f in sorted(ROOT.glob("*.py")):
        if f.name not in KEEP_ROOT_PY:
            dst = tools / f.name
            ok = git_mv(f, dst)
            if ok:
                print(f"  [mv] {f.name} → tools/")

    # ── Step 4: 移動 .sh (非 install.sh) 到 tools/ ───────────────
    print("\n[4] 移動 .sh → tools/")
    for f in sorted(ROOT.glob("*.sh")):
        if f.name != "install.sh":
            dst = tools / f.name
            ok = git_mv(f, dst)
            if ok:
                print(f"  [mv] {f.name} → tools/")

    # ── Step 5: 轉換所有 .py/.sh/.md/.txt 檔案內容（tools/）───────
    print("\n[5] 簡體→繁體（tools/ 內容）")
    count = 0
    for ext in ("*.py", "*.sh", "*.md", "*.txt"):
        for f in (ROOT / "tools").rglob(ext):
            if s2t_file_content(f):
                count += 1
    print(f"  已轉換 {count} 個檔案")

    # ── Step 6: 轉換根目錄核心 .py 內容 ──────────────────────────
    print("\n[6] 簡體→繁體（根目錄核心 .py）")
    for name in KEEP_ROOT_PY:
        p = ROOT / name
        if p.exists() and s2t_file_content(p):
            print(f"  [conv] {name}")

    # ── Step 7: 轉換 docs/ notes/ 內容 ───────────────────────────
    print("\n[7] 簡體→繁體（docs/）")
    count = 0
    for ext in ("*.py", "*.sh", "*.md", "*.txt"):
        for f in (ROOT / "docs").rglob(ext):
            if s2t_file_content(f):
                count += 1
    print(f"  已轉換 {count} 個檔案")

    print("\n整理完成！")

if __name__ == "__main__":
    main()
