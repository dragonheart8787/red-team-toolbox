任務：將下列 Runbook 片段轉為固定 Schema 的 JSON，再輸出對應 Markdown 章節。

輸入：
- runbook_steps: [
  {"goal":"列出隱藏端點","cmd":"ffuf -w ...","output_excerpt":"200 /admin","evidence":"ffuf_admin.json","mitre":"T1190"}
]

輸出（兩部分）：
1) JSON
{"steps":[{"goal":"...","command":"...","evidence_ref":"...","mitre_id":"T1190","key_findings":["..."],"next_actions":["..."]}]}

2) Markdown
### Step: 列出隱藏端點
- Command: ...
- Findings: ...
- Evidence: ...
- MITRE: T1190
- Next: ...



