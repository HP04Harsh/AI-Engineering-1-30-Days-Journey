from client import *

async def main():
    active_client = await connect()
    try:
        tools = await get_tools(active_client)
        weather = await execute_tool(active_client, "get_weather", {"city": "gondia"})
        print()
        print("==========  AI AGENT ===============")

        for tool in tools:
            print(tool.name)

        print(weather)
    finally:
        await disconnect(active_client)

if __name__ == "__main__":
    asyncio.run(main())