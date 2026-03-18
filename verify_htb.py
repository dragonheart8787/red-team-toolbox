#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""HTB 功能驗證"""

try:
    print("測試 1: 導入 HTBAutoAttacker...")
    from crto_red_team_assistant import HTBAutoAttacker
    print("✅ 導入成功")
    
    print("\n測試 2: 創建實例...")
    attacker = HTBAutoAttacker("127.0.0.1", "1")
    print("✅ 實例創建成功")
    
    print("\n測試 3: 測試方法...")
    service = attacker._identify_service(80)
    assert service == 'http'
    print("✅ 方法測試成功")
    
    print("\n🎉 所有測試通過！HTB 功能已就緒！")
    
except Exception as e:
    print(f"❌ 測試失敗: {e}")
    import traceback
    traceback.print_exc()

