import asyncio
import os
import sys
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def main() -> None:
    serverScript = (Path(__file__).parent / "fastMCPServer.py").resolve()
    server_params = StdioServerParameters(
        command = sys.executable,
        args = [str(serverScript)],
    )
    async with stdio_client(server_params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            # Call the 'add_numbers' tool on the server
            await session.initialize()
            print("MCP session initialized.")
            tools_response = await session.list_tools()
            print(f"Available tools: {tools_response}")
            for tool in tools_response.tools:
                print(f"Tool: {tool.name}, Description: {tool.description}")
            result = await session.call_tool("add_numbers", {"a": 5, "b": 3})
            print(f"Result from add_numbers: {result}")
            result = await session.call_tool("get_employee_info", {"employee_id": "1"})
            print(f"Result from get_employee_info: {result}")

if __name__ == "__main__":
    asyncio.run(main())