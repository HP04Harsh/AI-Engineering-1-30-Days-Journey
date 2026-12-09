import requests
from fastmcp import FastMCP

mcp = FastMCP("Weather-Server")

@mcp.tool()
async def get_weather(city: str = "Nagpur") -> str:
    """
    This function calculates weather of city.

    """
    response = requests.get(f"https://wttr.in/{city}?format=%C+%t", timeout=10)
    response.raise_for_status()
    return response.text.strip()


if __name__ == "__main__":
    mcp.run()