任務：根據 Ghidra headless 輸出（函式表、strings、imports、sections），列出值得聚焦的模組/函式、可觀測行為（檔案/網路/註冊表），並產出 3–5 個 Frida hook 思路（僅高層次）。

輸入：
- ghidra_json: { "functions":[...], "imports":[...], "strings":[...] }
- safety: "lab_only"

輸出（Markdown）：
## 觀察重點
- 可能的配置讀取點、網路交握位置、解密或解壓入口

## Hook 建議（高層次）
- 攔截 CreateFileW/RegSetValueExW 並記錄路徑與值
- 攔截 WinHTTP/WinInet 發送請求時的 URL 與 Header
- 攔截加解密調用的入參長度與返回碼

## 待驗證清單
- 輸入→輸出資料流
- 非預期的網路目的地



