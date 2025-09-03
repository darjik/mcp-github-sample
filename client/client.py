import asyncio
from mcp.client.streamable_http import streamablehttp_client
from mcp import ClientSession

async def main():
    server_url = "http://localhost:8000/mcp"  # Replace with your server's URL

    async with streamablehttp_client(server_url) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            print(f"Available tools: {[tool.name for tool in tools.tools]}")

            # Call a tool
            result = await session.call_tool('add_numbers', {'a': 5.0, 'b': 3.0})
            print(f"Tool call result: {result.content[0].text}")

if __name__ == "__main__":
    asyncio.run(main())