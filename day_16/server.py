import random
from datetime import datetime
from fastmcp import FastMCP

mcp = FastMCP("Day16-Tools")

@mcp.tool()
def current_time() -> str:
    """Returns current date and time."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

@mcp.tool()
def roll_dice(sides: int = 6) -> int:
    """Rolls a dice with given number of sides."""
    return random.randint(1, sides)

@mcp.tool()
def generate_password(length: int = 10) -> str:
    """Generates a random alphanumeric password."""
    chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*"
    return "".join(random.choice(chars) for _ in range(length))

if __name__ == "__main__":
    mcp.run()