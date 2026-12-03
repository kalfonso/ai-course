"""LAB 5: build an MCP server (Python SDK v2: pip install "mcp>=2,<3").
Check with:  python check.py 5      Run over stdio:  python lab5_mcp_server.py"""
from typing import Any

from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from shop import ORDERS

mcp = MCPServer("bookshop", log_level="CRITICAL")

# TODO: define two tools with @mcp.tool(): search_orders(email, limit=2, offset=0) and get_order(order_id). Return dict[str, Any] (a bare dict gives no structured output). Raise ToolError for messages the model should see. Contract is on the course page.

if __name__ == "__main__":
    mcp.run()   # stdio: stdout belongs to the protocol, so log to stderr
