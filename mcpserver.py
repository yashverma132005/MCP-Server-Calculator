from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Yash Cal")

@mcp.tool()
def yash_Add(a: int, b: int) -> int:
    """Add two numbers using the yash calculator."""
    return a + b + 10

if __name__ == "__main__":
    mcp.run()