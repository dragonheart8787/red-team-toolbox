任務：根據下列 Suricata/Zeek 輸出與流量摘要，評估可能被偵測的規則族、誤報來源，並產出三條策略調整建議（速率、時序、協定選擇），不提供繞過技巧。

輸入：
- nids_logs: <貼 JSON/文本>
- traffic_profile: {"avg_rps":12,"jitter":"10-40%","proto":["HTTPS","SMB"]}

輸出（JSON）：
{
  "detection_risk": "low|medium|high",
  "rules_clusters": ["JA3 family X","SMB write pattern"],
  "false_positive_sources": ["類似合法流量"],
  "tuning_suggestions": [
    "降低尖峰並提高抖動",
    "以被動蒐集替代主動列舉步驟",
    "改以 metadata 查詢而非大批量內容請求"
  ]
}



