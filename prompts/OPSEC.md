任務：對下列動作輸出一個 0–100 的可觀測性分數（越高越易被偵測），列出三個可能觸發的監控點（如 Windows Event ID、NIDS 規則），並給三條一般性的降噪建議（不含繞過技巧）。

輸入：
- action: <描述>
- environment: <edr/siem/網路基線描述（可選）>
- mode: <ctf | prolab | cert | adlab>

輸出（JSON）：
{
  "observability_score": 0,
  "likely_detections": [
    {"source":"Windows","indicator":"Event ID 4769","reason":"Kerberos 相關請求異常"}
  ],
  "noise_reduction_tips": [
    "降低請求頻率並加入抖動",
    "優先被動蒐集再主動探測",
    "避免不必要的落地行為"
  ],
  "notes": "模式限制與建議"
}



