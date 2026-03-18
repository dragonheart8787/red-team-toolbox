任務：把操作日誌與證據清單轉為 2–5 頁的報告草稿（Markdown），包含摘要、攻擊路徑、MITRE 對照、證據哈希與改善建議。

輸入：
- operations_log: <貼操作命令與核心輸出片段>
- evidences: [{"name":"ffuf_result.json","sha256":"...","ts":"2025-09-22T10:00:00Z"}]
- scope: <描述 engagement 範圍與限制>
- mitre_map: <可選：既有的 technique 對照>

限制：
- 僅做記錄與分析，不輸出 exploit 內容。
- 強制產出 Markdown。

輸出（Markdown）：
## 摘要
- 目標、範圍、時間線

## 攻擊路徑（概覽）
- 節點與步驟（文字化）

## 操作步驟（Runbook）
- Step N: 目標/目的/命令/關鍵輸出/下一步建議/對應 MITRE

## 證據（含雜湊）
- 檔名/sha256/時間戳

## 風險與緩解建議
- 技術面與程序面



