import asyncio
import os
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def main()-> None:
    # Create a temporary directory for testing
    temp_dir = Path("temp_test_dir")
    temp_dir.mkdir(exist_ok=True)

    # Create a test file in the temporary directory
    test_file_path = temp_dir / "test_file.txt"
    with open(test_file_path, "w") as f:
        f.write("This is a test file.")

    server_params = StdioServerParameters(
        command = "npx",
        args = ["-y",
        "@modelcontextprotocol/server-filesystem",
        str(temp_dir)
        ],
    )
    print (f"Starting stdio server with command: {server_params.command} {' '.join(server_params.args)}")


    async with stdio_client(server_params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            # Call the 'list_files' method on the server
            await session.initialize()
            print("MCP session initialized.")
            tools_response = await session.list_tools()
            print(f"Available tools: {tools_response}")
            for tool in tools_response.tools:
                print(f"Tool: {tool.name}, Description: {tool.description}")
            result = await session.call_tool("list_directory", {"path": str(temp_dir)})

            print(f"Result from list_files: {result}")
            for block in result.content:
                if hasattr(block, "text"):
                    print(f"File: {block.text}")

if __name__ == "__main__":
    asyncio.run(main())

    # Define the parameters for the stdio server
    # server_params = StdioServerParameters()

   


