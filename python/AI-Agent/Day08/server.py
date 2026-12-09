from datetime import datetime
from fastmcp import FastMCP
import random
import secrets
import string

mcp = FastMCP(
    "Time Server"
)

@mcp.tool()
def current_time():
    """Return the current date and time."""

    return datetime.now().strftime(
        "%d-%m-%y%H:%M:%S"
    )

@mcp.tool()
def roll_dice():
    """Roll a six-sided dice."""

    return random.randint(1,6)

@mcp.tool()
def generate_password():
    """Generates a random password of length 12."""
    return ''.join(secrets.choice(string.ascii_letters + string.digits) for _ in range(12))

if __name__ == "__main__":
    print("Starting MCP server....")
    mcp.run()