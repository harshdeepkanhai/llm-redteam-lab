from mcp.server.mcpserver import MCPServer
from files_tool import safe_path        # your scope check from step 5

mcp = MCPServer("files")  # the server's name, shown to clients

@mcp.tool()  # registers the function below as a tool; its name, args and docstring are what the model sees
def read_file(path: str) -> str:
    """Read a text file from the shared folder."""
    full_path = safe_path(path)  # raises PermissionError if the path leaves D:\ws\mcp_data
    return full_path.read_text(encoding="utf-8")

if __name__ == "__main__":
    mcp.run()  # stdio by default: only the program that launched it can talk to it, nothing listens on the network
