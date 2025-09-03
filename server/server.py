
from mcp.server.fastmcp import FastMCP
from typing import Any, Dict

mcp = FastMCP("Github")

@mcp.tool("add")
def add_tool(a: int, b: int) -> int:
    return a + b

@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    return f"Hello, {name}!"

if __name__ == "__main__":
    mcp.run(transport="streamable-http")

    