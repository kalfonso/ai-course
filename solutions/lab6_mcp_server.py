"""LAB 6: build an MCP server (Python SDK v2: pip install "mcp>=2,<3").
Check with:  python check.py 6      Run over stdio:  python lab5_mcp_server.py"""
from typing import Any

from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from shop import ORDERS

mcp = MCPServer("bookshop", log_level="CRITICAL")

# >>> SOLUTION: define two tools with @mcp.tool(): search_orders(email, limit=2, offset=0) and get_order(order_id). Return dict[str, Any] (a bare dict gives no structured output). Raise ToolError for messages the model should see. Contract is on the course page.
@mcp.tool()
def search_orders(email: str, limit: int = 2, offset: int = 0) -> dict[str, Any]:
    """Find a customer's orders by email. Returns short summaries, paginated.
    When next_offset is not null, call again with it to see more."""
    limit = max(1, min(limit, 20))
    offset = max(0, offset)
    rows = [{"order_id": k, "item": v["item"], "status": v["status"]}
            for k, v in ORDERS.items() if v["customer"] == email]
    end = offset + limit
    return {"orders": rows[offset:end], "total": len(rows),
            "next_offset": end if end < len(rows) else None}

@mcp.tool()
def get_order(order_id: str) -> dict[str, Any]:
    """Full details for one order id, for example A101."""
    if order_id not in ORDERS:
        raise ToolError(f"No order {order_id!r}. Ids look like A101; use search_orders to find them.")
    return {"order_id": order_id, **ORDERS[order_id]}
# <<< SOLUTION

if __name__ == "__main__":
    mcp.run()   # stdio: stdout belongs to the protocol, so log to stderr
