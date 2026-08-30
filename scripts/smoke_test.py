"""End-to-end smoke test for the A-Share MCP server.

Launches mcp_server.py over stdio (exactly as an MCP client would), lists all
registered tools, and exercises the network-free tools so the result is
deterministic even when the external Baostock data port is unreachable.
"""
import asyncio

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():
    params = StdioServerParameters(command="python", args=["mcp_server.py"])
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            tools = await session.list_tools()
            names = sorted(t.name for t in tools.tools)
            print(f"TOOL_COUNT = {len(names)}")
            print("REGISTERED TOOLS:")
            for n in names:
                print(f"  - {n}")

            async def call(name, args):
                print(f"\n===== call {name}({args}) =====")
                res = await session.call_tool(name, args)
                for c in res.content:
                    print(getattr(c, "text", str(c)))

            # Network-free tools -> deterministic, real responses.
            await call("get_market_analysis_timeframe", {"period": "quarter"})
            await call("normalize_stock_code", {"code": "600000"})
            await call("normalize_index_code", {"code": "hs300"})
            await call("list_tool_constants", {"kind": "frequency"})

            print("\nSMOKE_TEST_OK")


if __name__ == "__main__":
    asyncio.run(main())
