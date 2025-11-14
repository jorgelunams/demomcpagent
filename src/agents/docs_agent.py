"""
Documentation agent for Microsoft documentation queries.
"""

from typing import AsyncGenerator, Optional
from agent_framework import ChatAgent, MCPStreamableHTTPTool
from agent_framework.azure import AzureAIAgentClient
from azure.identity.aio import AzureCliCredential

from ..utils.azure_helpers import get_azure_credential
from config.settings import settings


async def create_docs_agent(
    mcp_server_url: Optional[str] = None,
    mcp_server_name: Optional[str] = None
) -> ChatAgent:
    """
    Create a documentation agent with MCP tools.
    
    Args:
        mcp_server_url: URL of the MCP server (defaults to settings)
        mcp_server_name: Name of the MCP server (defaults to settings)
        
    Returns:
        Configured ChatAgent for documentation queries
    """
    mcp_url = mcp_server_url or settings.mcp_server_url
    mcp_name = mcp_server_name or settings.mcp_server_name
    
    credential = await get_azure_credential()
    
    agent = ChatAgent(
        chat_client=AzureAIAgentClient(async_credential=credential),
        name="DocsAgent",
        instructions=(
            "You are a helpful assistant that can help with Microsoft documentation questions. "
            "Use the available MCP tools to search for and retrieve relevant documentation. "
            "Provide detailed, accurate answers based on the documentation found."
        ),
    )
    
    return agent


async def create_docs_agent_with_tools(
    mcp_server_url: Optional[str] = None,
    mcp_server_name: Optional[str] = None
) -> ChatAgent:
    """
    Create a documentation agent with pre-configured MCP tools.
    
    Args:
        mcp_server_url: URL of the MCP server (defaults to settings)
        mcp_server_name: Name of the MCP server (defaults to settings)
        
    Returns:
        ChatAgent with MCP tools configured at agent level
    """
    mcp_url = mcp_server_url or settings.mcp_server_url
    mcp_name = mcp_server_name or settings.mcp_server_name
    
    credential = await get_azure_credential()
    
    # Create agent with tools configured at agent level
    async with AzureAIAgentClient(async_credential=credential).create_agent(
        name="DocsAgent",
        instructions=(
            "You are a helpful assistant that can help with Microsoft documentation questions. "
            "Use the available MCP tools to search for and retrieve relevant documentation. "
            "Provide detailed, accurate answers based on the documentation found."
        ),
        tools=MCPStreamableHTTPTool(
            name=mcp_name,
            url=mcp_url,
        ),
    ) as agent:
        return agent