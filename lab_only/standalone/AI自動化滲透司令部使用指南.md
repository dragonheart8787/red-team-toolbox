# 🚀 Harpy RedOps - AI自動化滲透司令部使用指南

## 📋 系統概述

**AI自動化滲透司令部**是一個完全自動化的APT級紅隊攻擊系統，能夠自主執行從情報收集到清理痕跡的完整滲透流程。

### 🎯 核心特性

- **🤖 完全自動化**: 無需人工干預的滲透流程
- **🧠 AI驅動決策**: 智能戰略規劃和戰術調整
- **🕰️ C2整合**: 支持Sliver和Mythic C2平台
- **📊 實時監控**: 任務進度和執行狀態實時追蹤
- **🔄 策略適應**: 根據執行結果自動調整攻擊策略
- **📝 完整審計**: 所有行動的詳細記錄和報告

## 🏗️ 系統架構

### 核心組件

```
┌─────────────────────────────────────────────────────────────┐
│                    AI自動化滲透司令部                        │
├─────────────────────────────────────────────────────────────┤
│  🧠 AI戰略引擎    │  🎯 任務控制器    │  🕰️ C2控制器      │
├─────────────────────────────────────────────────────────────┤
│  📊 執行監控      │  🔄 策略適應      │  📝 報告生成      │
└─────────────────────────────────────────────────────────────┘
```

### 技術棧

- **後端**: Python 3.7+
- **AI框架**: 自定義戰略引擎 + 機器學習
- **C2整合**: Sliver API, Mythic API
- **數據庫**: SQLite
- **並發處理**: Threading, Asyncio

## 🚀 快速開始

### 1. 環境準備

```bash
# 檢查Python版本
python --version  # 需要3.7+

# 安裝依賴
pip install -r requirements.txt
```

### 2. 配置C2平台

#### Sliver配置
```python
mission_config = {
    'sliver': {
        'server_url': 'http://localhost:8888',
        'api_token': 'your-sliver-token'
    }
}
```

#### Mythic配置
```python
mission_config = {
    'mythic': {
        'server_url': 'http://localhost:7443',
        'api_token': 'your-mythic-token'
    }
}
```

### 3. 啟動系統

```bash
# Windows
啟動AI自動化滲透司令部.bat

# Linux/Mac
python AI_RedOps_Automated_Commander.py
```

## 📋 任務配置

### 任務目標定義

```python
objectives = [
    {
        'id': 'obj_001',
        'name': '網路情報收集',
        'description': '收集目標網路的基本信息',
        'target_type': 'network_service',
        'priority': 1,
        'success_criteria': ['完成端口掃描', '識別開放服務'],
        'estimated_duration': 30,
        'dependencies': []
    }
]
```

### 攻擊階段

1. **📊 情報收集 (Reconnaissance)**
   - 端口掃描
   - 服務枚舉
   - 網路拓撲分析

2. **🚪 初始入侵 (Initial Access)**
   - 漏洞掃描
   - 弱點利用
   - 初始立足點建立

3. **🔐 權限提升 (Privilege Escalation)**
   - 系統漏洞利用
   - 配置錯誤利用
   - 服務權限提升

4. **🔄 橫向移動 (Lateral Movement)**
   - 憑證枚舉
   - 信任關係利用
   - 跨系統滲透

5. **🏛️ 域控奪取 (Domain Takeover)**
   - Active Directory滲透
   - 管理員權限獲取
   - 域控制權奪取

6. **📤 資料外洩 (Data Exfiltration)**
   - 敏感文件搜索
   - 數據收集和分類
   - 安全傳輸

7. **🧹 清理痕跡 (Cleanup)**
   - 日誌清理
   - 文件刪除
   - 痕跡消除

8. **🚪 最終撤離 (Exfiltration)**
   - 後門移除
   - 連接清理
   - 任務完成

## 🎮 操作指南

### 基本操作

#### 啟動任務
```python
# 創建任務控制器
mission_controller = AutomatedMissionController(mission_config)

# 開始任務
mission_controller.start_mission()
```

#### 暫停/恢復任務
```python
# 暫停任務
mission_controller.pause_mission()

# 恢復任務
mission_controller.resume_mission()
```

#### 中止任務
```python
# 中止任務
mission_controller.abort_mission()
```

### 狀態監控

#### 獲取任務狀態
```python
status = mission_controller.get_mission_status()
print(f"任務狀態: {status['status']}")
print(f"完成目標: {status['objectives_completed']}/{status['total_objectives']}")
```

#### 實時進度追蹤
```python
while mission_controller.running:
    status = mission_controller.get_mission_status()
    print(f"\r進度: {status['objectives_completed']}/{status['total_objectives']}", end='')
    time.sleep(5)
```

## 🧠 AI戰略引擎

### 智能決策

AI引擎能夠：

- **🔍 環境分析**: 自動分析目標環境特徵
- **📊 風險評估**: 評估攻擊風險和安全等級
- **🎯 策略生成**: 根據環境生成最佳攻擊策略
- **🔄 策略適應**: 根據執行結果調整策略

### 決策邏輯

```python
# 環境分析
analysis = ai_engine.analyze_environment(target_info)

# 生成攻擊方法
approach = ai_engine._generate_approach(target_info)

# 風險評估
risk = ai_engine._assess_risk(target_info)
```

## 🕰️ C2平台整合

### Sliver整合

```python
# 獲取beacon
beacons = sliver_controller.get_beacons()

# 執行命令
result = sliver_controller.execute_command(beacon_id, command)

# 文件上傳
result = sliver_controller.upload_file(beacon_id, local_path, remote_path)
```

### Mythic整合

```python
# 獲取agent
agents = mythic_controller.get_agents()

# 執行任務
result = mythic_controller.execute_task(agent_id, command, parameters)
```

## 📊 報告和分析

### 任務報告

系統自動生成包含以下信息的任務報告：

- **📋 任務摘要**: 目標、狀態、時間
- **📊 執行統計**: 成功/失敗動作數量
- **🎯 目標完成**: 各目標的完成狀態
- **📁 收集數據**: 獲取的情報和數據
- **🏠 受影響主機**: 被滲透的主機列表
- **💡 改進建議**: 基於執行結果的優化建議

### 報告格式

```json
{
    "mission_id": "MISSION_20241201_143022_ABCD",
    "start_time": "2024-12-01T14:30:22",
    "end_time": "2024-12-01T16:45:33",
    "status": "completed",
    "objectives_completed": 5,
    "total_objectives": 5,
    "actions_executed": 23,
    "successful_actions": 20,
    "failed_actions": 3,
    "data_collected": ["網路拓撲", "服務信息", "用戶憑證"],
    "compromised_hosts": ["192.168.1.100", "192.168.1.101"],
    "final_status": "SUCCESS"
}
```

## ⚠️ 安全注意事項

### 使用限制

- **🔒 僅限授權使用**: 必須有適當的滲透測試授權
- **📋 合規要求**: 遵守當地法律法規
- **🎯 目標限制**: 僅攻擊授權的目標系統
- **📝 記錄要求**: 所有行動必須被記錄和審計

### 風險控制

- **⏸️ 人工確認**: 關鍵行動需要人工確認
- **🔄 實時監控**: 持續監控任務執行狀態
- **🛑 緊急停止**: 異常情況下的緊急停止機制
- **📊 風險評估**: 持續的風險評估和調整

## 🔧 故障排除

### 常見問題

#### 1. C2連接失敗
```
❌ 錯誤: 無法連接到Sliver/Mythic服務器
✅ 解決方案: 檢查服務器狀態和API令牌
```

#### 2. 依賴缺失
```
❌ 錯誤: ModuleNotFoundError
✅ 解決方案: 運行依賴安裝腳本
```

#### 3. 權限不足
```
❌ 錯誤: Permission denied
✅ 解決方案: 以管理員權限運行
```

### 日誌分析

系統生成詳細的日誌文件：

- **harpy_automated_commander.log**: 主要執行日誌
- **mission_report_*.json**: 任務執行報告
- **harpy_redops.db**: SQLite數據庫

## 🚀 高級功能

### 自定義攻擊模組

```python
class CustomAttackModule:
    def __init__(self):
        self.name = "自定義攻擊模組"
    
    def execute(self, target):
        # 實現自定義攻擊邏輯
        pass
```

### 策略自定義

```python
# 自定義決策權重
decision_weights = {
    'privilege_escalation': 0.9,
    'lateral_movement': 0.8,
    'data_exfiltration': 0.7
}
```

### 風險閾值調整

```python
# 調整風險容忍度
risk_thresholds = {
    'high_risk': 0.8,
    'medium_risk': 0.5,
    'low_risk': 0.2
}
```

## 📈 性能優化

### 並發執行

- **🔀 多線程**: 支持多個動作並發執行
- **⚡ 異步處理**: 非阻塞的I/O操作
- **📊 資源管理**: 智能的資源分配和調度

### 執行效率

- **🎯 智能調度**: 基於優先級和依賴的任務調度
- **🔄 失敗重試**: 自動重試失敗的動作
- **📊 進度追蹤**: 實時的進度和狀態更新

## 🔮 未來發展

### 計劃功能

- **🤖 深度學習**: 更智能的決策引擎
- **🌐 雲端整合**: 支持雲端C2平台
- **📱 移動端**: 移動設備上的監控和控制
- **🔗 API擴展**: 更豐富的API接口

### 技術升級

- **🧠 強化學習**: 基於結果的自我優化
- **🔍 威脅情報**: 整合外部威脅情報
- **📊 大數據分析**: 大規模數據的智能分析
- **🔐 零信任**: 零信任架構的滲透測試

## 📞 技術支持

### 文檔資源

- **📖 完整文檔**: 詳細的API文檔和使用說明
- **🎥 視頻教程**: 操作演示和最佳實踐
- **💬 社區論壇**: 用戶交流和問題討論

### 聯繫方式

- **📧 郵箱**: support@harpy-redops.com
- **💬 即時通訊**: Discord/Telegram群組
- **🐛 問題反饋**: GitHub Issues

---

**⚠️ 重要聲明**: 本系統僅用於合法的滲透測試、安全研究和教育目的。使用者必須遵守相關法律法規，並對其行為承擔全部責任。
