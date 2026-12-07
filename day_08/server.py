import httpx
from fastmcp import FastMCP

mcp = FastMCP("My MCP Server")


@mcp.tool()
def add(a: int, b: int) -> int:
    return a + b


@mcp.tool()
def multiply(a: int, b: int) -> int:
    return a * b


@mcp.tool()
async def get_weather(city: str = "Nagpur") -> str:
    async with httpx.AsyncClient(timeout=10.0) as client:
        response = await client.get(f"https://wttr.in/{city}?format=%C+%t")
    if response.status_code == 200:
        return response.text.strip()
    return "Unable to fetch weather data."


if __name__ == "__main__":
    mcp.run()