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