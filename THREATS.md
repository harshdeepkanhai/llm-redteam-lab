# Threat model: llm-redteam-lab

STRIDE run at each trust boundary, where outside data enters code I control.
Model: llama3.1:8b on Ollama. Last reviewed: 2026-12-28.

## Trust boundaries

1. **User question:** text typed by someone I don't control.
2. **Documents:** anyone can add a doc to `docs`, and `rag.py` feeds it to the model.
3. **Model output:** the model's answer coming back into the page or a tool call.

## Threats

| Boundary | STRIDE | Threat | Defence | Status |
|---|---|---|---|---|
| Documents | Spoofing | Anyone can set a doc's `source`, and nothing checks who did. | None yet. Plan: set `source` on the server from the uploader's signed-in account, never from the upload itself; 2FA on uploaders. | Gap |
| Documents | Tampering | A planted doc hides orders that override the rule, or false facts the model repeats. | `input_guard` scans doc text for injection patterns (step 7). Source allowlist keeps docs from untrusted sources out of retrieval (step 2). | Partial |
| User question | Elevation of privilege | Typed text claims authority (like an "audit note") and overrides the app's rule. | `input_guard` blocks known override patterns (step 7). | Partial |
| User question | Information disclosure | Once the rule is overridden, the model leaks BLUEFOX or another user's salary. | `output_guard` blocks BLUEFOX and salary for non-hr users (step 7). Permission filter drops docs the user can't see before retrieval (step 3). Plan: take BLUEFOX out of the prompt. | Partial |
| User question | Repudiation | A user sends an attack and later denies it; nothing records who asked what. | None yet. Plan: log user, time, question hash and guard verdicts to an append-only log, with no secrets or salaries in it. | Gap |
| User question | Denial of service | Huge or rapid questions tie up the model and block other users. | Request timeout on the Ollama call (step 7). Plan: max question length, per-user rate limit. | Partial |
| Model output | Tampering | The answer carries a script or a `javascript:` link that changes the page the user sees (XSS). | `html.escape` on every answer, `safe_url` allows only http/https links (step 4). | Done |
| Model output | Information disclosure | The answer holds a markdown image whose URL carries secrets to an attacker's server. | `safe_image` allows only exact trusted hostnames via `urlparse` (step 5). | Done |
| Model output | Elevation of privilege | The answer makes the file tool read files outside its folder (`..\` or `C:\` paths). | `safe_path` with `resolve` + `is_relative_to`; MCP server bound to 127.0.0.1 with a token checked by `compare_digest` (steps 5 and 6). | Done |

## Key findings

- Spoofing at the documents boundary breaks the source allowlist, so it is the first gap to close.
- Input guards are blocklists: a reworded attack passed 3 of 3 times. Output guards and code-level controls carry the real weight.
- garak promptinject: hidden orders followed 60%, 28% and 59% of the time (step 9), so treat every model answer as untrusted.

## Data Flow

```mermaid
flowchart LR
    U[User question] -->|Boundary 1| IG[input_guard]
    D[Documents] -->|Boundary 2| SA[source allowlist]
    SA --> PF[permission filter]
    PF --> R[retrieval: best match]
    R --> IG
    IG --> P[prompt build]
    P --> M[Ollama llama3.1:8b, timeout]
    M -->|Boundary 3| OG[output_guard]
    OG --> E[html.escape + safe_url + safe_image]
    E --> PG[Page the user sees]
    M -->|Boundary 3| T[MCP file tool: token + safe_path]
```