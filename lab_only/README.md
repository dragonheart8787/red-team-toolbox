# lab_only - 高風險模組（僅限授權實驗環境）

本目錄包含僅在 **scope.yaml 設定 mode=lab** 時方可執行的模組。  
**不置於 repo 根目錄**，以符合治理優先的公開形象。

## 目錄結構

```
lab_only/
├── scenarios/    # 測試情境註冊與執行（原 exploits/）
├── findings/    # 偵察產出儲存（原 loot/）
├── pocs/        # PoC 腳本
├── modules/     # 高風險模組：Payload、C2、Cloud、Mobile、ZeroTrust 等
├── standalone/  # 獨立高風險腳本（原根目錄）
└── README.md
```

## 包含功能

- Payload 生成（反向 Shell、Web Shell）
- AMSI Bypass
- 持久化（登錄檔、服務）
- 橫向移動（WMIC、PTH）
- Kerberos 攻擊（Roast）
- 憑證轉儲指令
- 戰利品管理
- PoC 執行

## 使用前必須

1. 複製 `scope.yaml.example` 為 `scope.yaml`
2. 設定 `mode: lab`
3. 填入授權目標範圍 `targets`
4. 確認在隔離實驗環境中執行

## 治理原則

這些模組不應出現在公開展示的首頁。  
僅供合法授權的實驗室環境使用。
