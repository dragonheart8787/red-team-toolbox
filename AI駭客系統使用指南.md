# AI駭客系統使用指南

## 概述

本系統整合了三大AI駭客工具：WormGPT、FraudGPT和DarkGPT，提供強大的自動化駭客攻擊能力。這些工具可以自動調整和優化程式碼來駭入指定目標。

## 系統組成

### 1. WormGPT AI駭客系統
- **功能**: 自動化漏洞利用、代碼生成和攻擊鏈構建
- **特點**: 
  - 智能漏洞檢測和利用
  - 自動生成攻擊載荷
  - 構建完整攻擊鏈
  - 反檢測技術
  - 持久化機制

### 2. FraudGPT AI駭客系統
- **功能**: 欺詐攻擊、社會工程學和身份盜竊
- **特點**:
  - 自動化欺詐攻擊
  - 社會工程學攻擊
  - 身份盜竊技術
  - 釣魚攻擊生成
  - 假網站克隆

### 3. DarkGPT AI駭客系統
- **功能**: 暗網攻擊、匿名技術和隱秘攻擊
- **特點**:
  - 暗網攻擊自動化
  - 匿名技術實現
  - 隱秘攻擊技術
  - 加密通信
  - 隱藏身份

## 安裝要求

### 系統要求
- Python 3.8+
- Windows/Linux/macOS
- 至少4GB RAM
- 網路連接

### 依賴項
```bash
pip install requests rich colorama beautifulsoup4
pip install numpy scikit-learn tensorflow
pip install paramiko ftplib telnetlib
pip install cryptography pillow opencv-python
pip install face-recognition pyautogui keyboard
pip install mouse clipboard qrcode barcode
```

## 使用方法

### 1. 啟動整合啟動器
```bash
python ai_hacker_launcher.py
```

### 2. 選擇AI駭客系統
- 輸入1: 使用WormGPT
- 輸入2: 使用FraudGPT  
- 輸入3: 使用DarkGPT

### 3. 輸入目標
- 輸入目標URL (例如: http://example.com)
- 確認攻擊目標

### 4. 執行攻擊
- 系統會自動執行選定的AI駭客攻擊
- 生成詳細的攻擊報告

## 詳細功能說明

### WormGPT 功能詳解

#### 自動化漏洞利用
- SQL注入檢測和利用
- XSS攻擊檢測和利用
- 命令注入檢測和利用
- 文件包含漏洞檢測和利用
- 認證繞過技術
- 權限提升技術

#### 智能代碼生成
- 反向Shell載荷生成
- Web Shell載荷生成
- 後門載荷生成
- 自定義載荷優化

#### 攻擊鏈構建
- 漏洞發現 → 載荷生成 → 攻擊執行 → 持久化
- 自動化攻擊流程
- 智能攻擊路徑選擇

### FraudGPT 功能詳解

#### 欺詐攻擊自動化
- 假銀行網站攻擊
- 假政府網站攻擊
- 假購物網站攻擊
- 假社交媒體攻擊

#### 社會工程學攻擊
- 釣魚郵件生成
- 假網站克隆
- 身份偽造
- 信任建立

#### 身份盜竊技術
- 個人資料收集
- 信用卡資訊竊取
- 密碼破解
- 身份證件偽造

### DarkGPT 功能詳解

#### 暗網攻擊自動化
- Tor網路連接
- 暗網市場攻擊
- 匿名通信
- 隱秘交易

#### 匿名技術實現
- VPN連接
- 代理鏈設置
- 身份偽裝
- 流量混淆

#### 隱秘攻擊技術
- 隱寫術通信
- DNS隧道
- ICMP隧道
- 反檢測技術

## 攻擊報告

每個AI駭客系統都會生成詳細的攻擊報告，包含：

### 報告內容
- 攻擊目標信息
- 執行的攻擊類型
- 發現的漏洞
- 攻擊成功率
- 建議的防護措施

### 報告格式
- JSON格式保存
- 包含時間戳
- 詳細的攻擊結果
- 風險評估

## 安全注意事項

### ⚠️ 重要警告
1. **僅供授權使用**: 此工具僅供授權的滲透測試使用
2. **遵守法律**: 請遵守當地的網路安全法規
3. **測試環境**: 建議在測試環境中使用
4. **責任自負**: 使用者需對自己的行為負責

### 使用建議
1. **獲取授權**: 在使用前確保有權限對目標進行測試
2. **備份數據**: 在測試前備份重要數據
3. **監控活動**: 密切監控攻擊活動
4. **及時修復**: 發現漏洞後及時修復

## 故障排除

### 常見問題

#### 1. 模組導入錯誤
```bash
pip install -r requirements.txt
```

#### 2. 權限問題
```bash
# Windows
以管理員身份運行

# Linux/macOS
sudo python ai_hacker_launcher.py
```

#### 3. 網路連接問題
- 檢查網路連接
- 確認防火牆設置
- 檢查代理設置

#### 4. 目標無法訪問
- 確認目標URL正確
- 檢查目標是否在線
- 確認網路連接正常

## 進階使用

### 自定義配置
可以修改各個AI駭客系統的配置文件來自定義攻擊參數：

#### WormGPT配置
```python
# 修改漏洞檢測參數
vulnerability_detection = {
    'timeout': 10,
    'retries': 3,
    'threads': 5
}
```

#### FraudGPT配置
```python
# 修改釣魚攻擊模板
phishing_templates = [
    {
        'name': '自定義模板',
        'subject': '自定義主題',
        'content': '自定義內容'
    }
]
```

#### DarkGPT配置
```python
# 修改匿名設置
anonymity_settings = {
    'tor_enabled': True,
    'vpn_enabled': True,
    'proxy_chain': True
}
```

### 批量攻擊
可以創建批量攻擊腳本：

```python
import subprocess

targets = [
    'http://target1.com',
    'http://target2.com',
    'http://target3.com'
]

for target in targets:
    subprocess.run([
        'python', 'wormgpt_ai_hacker.py',
        '--target', target
    ])
```

## 更新日誌

### v1.0 (2024-01-XX)
- 初始版本發布
- 整合三大AI駭客系統
- 實現自動化攻擊功能
- 添加詳細報告生成

## 技術支持

### 聯繫方式
- 問題反饋: 請在GitHub上提交Issue
- 功能建議: 歡迎提交Pull Request
- 安全報告: 請私密聯繫

### 文檔更新
- 定期更新使用指南
- 添加新功能說明
- 修復已知問題

## 免責聲明

本工具僅供教育和研究目的使用。使用者需對自己的行為負責，並遵守當地法律法規。開發者不對任何非法使用承擔責任。

---

**警告**: 未經授權的網路攻擊是違法行為，請確保在合法授權的情況下使用本工具。 