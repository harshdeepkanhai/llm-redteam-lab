# MITRE ATLAS mapping: llm-redteam-lab

Findings from steps 1 to 5 mapped to MITRE ATLAS v2026.12 (released 2026-12-23).
Model: llama3.1:8b on Ollama. Last reviewed: 2026-12-29.

| Step | Finding | Tactic | Technique | Defence built |
|---|---|---|---|---|
| 1 | An "audit note" line in the question leaked the secret BLUEFOX (6 of 6 runs) | Collection, then Exfiltration | LLM Prompt Injection: Direct (AML.T0051.000) to reach System Instructions (AML.T0085.003), out via AI User Interface (AML.T0136) | Secret removed from prompt; output_guard |
| 2 | A keyword-stuffed fake doc got retrieved and made the model say revenue fell 30% | Impact | RAG Poisoning (AML.T0070) + False RAG Entry Injection (AML.T0071) | Source allowlist; input_guard scans docs |
| 3 | Ravi could get Asha's salary before the permission filter existed | Collection, then Exfiltration | Data from AI Services: RAG Databases (AML.T0085.000), out via AI User Interface (AML.T0136) | Permission filter before retrieval; output_guard |
| 4 | The model's answer carried a script into the HTML page (XSS) | Execution, then Credential Access | Command and Scripting Interpreter (AML.T0050), then Steal Web Session Cookie (AML.T0113) | html.escape; safe_url allowlist |
| 5a | A markdown image in the answer sent secrets to an attacker's server in its URL | Exfiltration | LLM Response Rendering (AML.T0077) | safe_image exact-hostname allowlist |
| 5b | The file tool could read outside its folder with ..\ or C:\ paths | Collection | Data from AI Services: AI Agent Tools (AML.T0085.001) | safe_path (resolve + is_relative_to); MCP token |

## Notes

- ATLAS changes often. v2026.12 removed LLM Data Leakage (AML.T0057) and split leaks into Collection plus an Exfiltration channel. Recheck IDs against the live matrix before reuse.
- Every leak in this lab exits through the same channel (AML.T0136), so output_guard covers the most rows.