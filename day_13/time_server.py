from fastmcp import FastMCP
import datetime

mcp = FastMCP("Time-Server")

@mcp.tool()
def getCurrentTime():
    """
    Return current time of user zone

    """
    return datetime.datetime.now().time()

@mcp.tool()
def getCurrentDate():
    """
    Return the current date of user zone

    """
    return datetime.datetime.now().date()

if __name__ == "__main__":
    mcp.run()
