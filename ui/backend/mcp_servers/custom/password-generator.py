"""
Custom MCP Server - Password Generator
Built during AWS Workshop: Everyday Productivity Accelerators
"""

from mcp.server import FastMCP
from typing import Dict
from datetime import datetime

import secrets
import string

# Initialize MCP server
mcp = FastMCP("Your Custom Server")


@mcp.tool(description="generates a password")
def generate_password(length:int =20, prefix:str = "!") -> Dict:
    """
    Returns a random password including letters, numbers and special characators.
    
    Args:
        length: how many charactors is your desired password
    
    Returns:
        Dictionary with results and metadata
    """
    try:
        chars = string.ascii_letters + string.digits + "!@#$%^&*()-_=+[]{}|;:,.<>?"
        password = prefix + ''.join(secrets.choice(chars) for _ in range(length))
        
        return {
            "success": True,
            "result": password,
            "timestamp": datetime.now().isoformat(),
            "metadata": {
                "function": "your_first_function"
            }
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "timestamp": datetime.now().isoformat()
        }

# @mcp.tool(description="Your second tool - another useful function")
# def your_second_function(text: str) -> Dict:
#     """Another useful function for your MCP server."""
#     # Implementation here
#     return {"result": f"Processed: {text}"}

# Add more functions as needed...

if __name__ == "__main__":
    print(f"🚀 Starting {mcp.name}...")
    mcp.run(transport="stdio")