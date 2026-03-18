#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""验证所有文件是否创建成功"""

from pathlib import Path

files = [
    '🎓合法测试环境管理器.py',
    '🚀一键启动测试环境.bat',
    '📚合法测试环境完整指南.md',
    '⚡快速参考卡.txt',
    '🎉测试环境集成完成报告.md'
]

print("="*60)
print("  文件验证")
print("="*60)

success = 0
for f in files:
    p = Path(f)
    if p.exists():
        size = p.stat().st_size
        print(f"✅ {f} ({size:,} bytes)")
        success += 1
    else:
        print(f"❌ {f} - 不存在")

print("="*60)
print(f"\n✅ {success}/{len(files)} 文件创建成功！\n")

if success == len(files):
    print("🎉 所有文件已完成！可以开始使用了！")
else:
    print("⚠️ 部分文件缺失，请检查")

