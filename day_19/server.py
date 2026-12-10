import random
from datetime import datetime
from fastmcp import FastMCP

mcp = FastMCP("ToolsServer")

@mcp.tool()
def current_time() -> str:
    """Returns current date and time."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

@mcp.tool()
def roll_dice(sides: int = 6) -> int:
    """Rolls a dice with given number of sides."""
    return random.randint(1, sides)

if __name__ == "__main__":
    mcp.run()