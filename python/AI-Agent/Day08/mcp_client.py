from fastmcp import Client

async def connect():
    """Connect to the MCP server"""

    client = Client("Server.py")
    await client.__aenter__()                     # for connecting the MCP server
    print("Connected to MCP server")

    return client

async def disconnect(client):
    """Close the MCP connection."""

    await client.__aexit__(
        None,
        None,
        None
    )

async def discover_tools(client):
    """Retrieve all tools from the server"""

    tools = await client.list_tools()

    return tools

async def execute_tool(
        client,
        tool_name,
        arguments=None
):
    """Execute a tool"""
    if arguments is None:
        arguments = {}

    return await client.call_tool(
        tool_name,
        arguments
    )
    