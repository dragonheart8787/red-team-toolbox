任務：依據目標技術指紋，輸出建議的字典/參數組合與優先順序，並產生可以直接執行的「枚舉命令清單」（非 exploit）。

輸入：
- tech_fingerprint: {"http_server":"Apache/2.4.49","cms":"WordPress","lang":"PHP"}
- constraints: {"rate":"moderate","mode":"ctf"}

輸出（JSON）：
{
  "dictionaries": ["SecLists/Discovery/Web-Content/common.txt","wordlists/wp-plugins.txt"],
  "param_patterns": ["id","page","user","redirect"],
  "enum_commands": [
    "whatweb http://TARGET",
    "ffuf -w SecLists/... -u http://TARGET/FUZZ -fc 404 -t 40",
    "wpscan --url http://TARGET --api-token XXXXX"
  ],
  "notes": "為何這些字典/順序"
}



