import asyncio
from fastmcp import Client

async def main():
    async with Client('http://127.0.0.1:8001/mcp') as client:
        print('Tools:', [tool.name for tool in await client.list_tools()])
        print(await client.call_tool('get_customer_details', {'customer_id': 1001}))

if __name__ == '__main__':
    asyncio.run(main())
