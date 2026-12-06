from fastmcp import FastMCP
from datetime import datetime
import random
import string

mcp = FastMCP("utility-tools-server")


@mcp.tool
def get_current_time() -> str:
    """Returns the current date and time formatted nicely."""
    return datetime.now().strftime("%Y-%m-%d %I:%M:%S %p")


@mcp.tool
def roll_dice() -> str:
    """Simulates rolling a standard 6-sided die and returns the outcome."""
    return f"You rolled a {random.randint(1, 6)}"


@mcp.tool
def generate_password() -> str:
    """Generates a secure random 12-character password containing letters, digits, and symbols."""
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    return "".join(random.choice(chars) for _ in range(12))


if __name__ == "__main__":
    print("Starting Utility MCP Server...")
    mcp.run()