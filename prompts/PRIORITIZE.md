任務：根據以下輸入（nmap JSON、ffuf JSONL、可選 BloodHound 摘要），輸出前 5 項最值得優先測試的目標或服務，並給出理由與下一步建議命令。只提供命令，不提供 exploit 程式碼。

輸入：
- nmap_json: <貼上 nmap JSON>
- ffuf_jsonl: <貼上 ffuf JSONL（可選）>
- bloodhound_summary: <貼上節點/邊屬性摘要（可選）>
- engagement_mode: <ctf | prolab | cert | adlab>

限制：
- 僅產出命令建議（如 nmap、ffuf、ldapsearch、impacket 範例用法），嚴禁提供 exploit 程式或攻擊 payload。
- 按成功機率與影響力排序，兼顧 engagement_mode 的噪音/速率考量。

輸出（JSON）：
{
  "top_findings": [
    {
      "target": "10.10.10.10:80",
      "service": "http",
      "severity": "high|medium|low",
      "reasons": ["版本脆弱點可能性", "敏感端點", "常見弱配"],
      "suggested_next_steps": [
        "whatweb http://10.10.10.10",
        "ffuf -w wordlist.txt -u http://10.10.10.10/FUZZ -fc 404",
        "nmap -sV -p80 --script=http-enum 10.10.10.10"
      ],
      "notes": "任何其他上下文"
    }
  ]
}



