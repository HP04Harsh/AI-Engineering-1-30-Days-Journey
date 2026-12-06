from fastmcp import Client


class MCPClientManager:

    def __init__(self, server_script: str = "server.py"):
        self.server_script = server_script
        self.client = Client(server_script)

    async def connect(self):
        """Starts the server subprocess and connects over the MCP protocol."""
        await self.client.__aenter__()

    async def disconnect(self):
        """Gracefully terminates the server subprocess."""
        await self.client.__aexit__(None, None, None)

    async def discover_tools(self) -> list:
        """Asks the MCP server for all available tools and their metadata."""
        tools_result = await self.client.list_tools()
        return tools_result

    async def execute_tool(self, tool_name: str, arguments: dict = None) -> str:
        """Calls a tool on the MCP server and extracts the text result."""
        if arguments is None:
            arguments = {}

        result = await self.client.call_tool(tool_name, arguments)

        # FastMCP returns a list of content blocks
        if result and len(result) > 0:
            return result[0].text
        return "No output returned by tool."