import os
import secrets

import uvicorn
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse
from mcp.server.mcpserver import MCPServer
from files_tool import safe_path

TOKEN = os.environ["MCP_TOKEN"] # from the environment, never in code; crashes on start if missing (fail closed)

mcp = MCPServer("files")

@mcp.tool()
def read_file(path: str) -> str:
    """Read a text file from the shared folder."""
    return safe_path(path).read_text(encoding="utf-8")

class TokenCheck(BaseHTTPMiddleware):
    # runs before every request reaches the MCP server
    async def dispatch(self, request, call_next):
        header = request.headers.get("authorization", "")
        sent = header.removeprefix("Bearer ")
        # constant-time compare, so response time leaks nothing about the token
        if not secrets.compare_digest(sent, TOKEN):
            return JSONResponse({"error": "unauthorized"}, status_code=401)  # generic, no details
        return await call_next(request)

app = mcp.streamable_http_app()  # the MCP server as a normal web app
app.add_middleware(TokenCheck)

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)  # localhost only, not 0.0.0.0