"""
MCP (Model Context Protocol) tool utilities.
"""

from typing import Optional
from agent_framework import MCPStreamableHTTPTool

from config.settings import settings


def create_mcp_tool(
    name: Optional[str] = None,
    url: Optional[str] = None
) -> MCPStreamableHTTPTool:
    """
    Create an MCP tool with default configuration.
    
    Args:
        name: Name of the MCP tool (defaults to settings)
        url: URL of the MCP server (defaults to settings)
        
    Returns:
        Configured MCPStreamableHTTPTool
    """
    tool_name = name or settings.mcp_server_name
    tool_url = url or settings.mcp_server_url
    
    return MCPStreamableHTTPTool(
        name=tool_name,
        url=tool_url,
    )


def create_docs_mcp_tool() -> MCPStreamableHTTPTool:
    """
    Create a documentation-specific MCP tool.
    
    Returns:
        MCPStreamableHTTPTool configured for Microsoft Learn documentation
    """
    return create_mcp_tool(
        name="Microsoft Learn MCP",
        url="https://learn.microsoft.com/api/mcp"
    )


def create_custom_mcp_tool(name: str, url: str) -> MCPStreamableHTTPTool:
    """
    Create a custom MCP tool with specific configuration.
    
    Args:
        name: Name of the custom MCP tool
        url: URL of the custom MCP server
        
    Returns:
        Configured MCPStreamableHTTPTool
    """
    return MCPStreamableHTTPTool(
        name=name,
        url=url,
    )