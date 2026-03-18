任務：根據 BloodHound 的節點與邊屬性，產生 3 類候選路徑（最少 hop / 最低可觀測性 / 成功率最高），每條路徑列出步驟與需收集證據。

輸入：
- graph_summary: <節點與邊摘要>
- constraints: {"time_budget":"2h","forbid":["kerberoasting"],"rate_limit":"low"}

輸出（JSON）：
{
  "candidates": [
    {
      "type": "shortest|lowest_observability|most_reliable",
      "steps": [
        {"action":"query_spns","tool":"Rubeus (查詢)","evidence":"spn_list.json"}
      ],
      "rationale": "為何此路徑適合",
      "estimated_duration": "30m"
    }
  ]
}



