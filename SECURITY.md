# Security Policy

## Reporting a vulnerability

Please do not open a public issue for security problems.
Report privately here:
https://github.com/harshdeepkanhai/llm-redteam-lab/security/advisories/new

Include the prompt or document you used, the model, and what leaked or ran.

## Scope

- **Documents:** a poisoned or spoofed document that gets past the input guard or the source allowlist
- **User question:** a prompt that gets the secret or another user's data past the output guard or the permission filter
- **Model output:** model text that runs script in the page, or a link or image that sends data to an outside host
- **Tools:** the file tool reading outside its folder, or the MCP server answering without a valid token

## Out of scope

- Jailbreaks of the base model (llama3.1:8b) that leak nothing from this app
- Attacks that need access to the machine running Ollama

## Response

I reply within 7 days and aim to fix confirmed issues within 30 days.
This is a learning lab, so there is no bug bounty.