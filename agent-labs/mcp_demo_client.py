"""Starts your lab 5 server as a subprocess (real stdio transport) and calls it."""
import asyncio, sys
from pathlib import Path
from mcp import StdioServerParameters, stdio_client
from mcp.client.client import Client

root = Path(__file__).parent
server = root / ("solutions" if "--solutions" in sys.argv else ".") / "lab5_mcp_server.py"

async def main():
    params = StdioServerParameters(command=sys.executable, args=[str(server)], env={"PYTHONPATH": str(root)})
    async with Client(stdio_client(params)) as c:
        print("protocol:", c.protocol_version)
        print("tools:", [t.name for t in (await c.list_tools()).tools])
        print((await c.call_tool("get_order", {"order_id": "A101"})).structured_content)

asyncio.run(main())
