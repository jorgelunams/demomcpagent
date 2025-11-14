"""
Configuration settings for the Azure AI Agent Framework Demo.
"""

from typing import Optional
from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # Azure Configuration
    azure_client_id: Optional[str] = Field(None, env="AZURE_CLIENT_ID")
    azure_client_secret: Optional[str] = Field(None, env="AZURE_CLIENT_SECRET")
    azure_tenant_id: Optional[str] = Field(None, env="AZURE_TENANT_ID")
    azure_subscription_id: Optional[str] = Field(None, env="AZURE_SUBSCRIPTION_ID")
    
    # Azure AI Projects
    azure_ai_project_connection_string: Optional[str] = Field(
        None, env="AZURE_AI_PROJECT_CONNECTION_STRING"
    )
    
    # MCP Server Configuration
    mcp_server_url: str = Field(
        "https://learn.microsoft.com/api/mcp", 
        env="MCP_SERVER_URL"
    )
    mcp_server_name: str = Field(
        "Microsoft Learn MCP", 
        env="MCP_SERVER_NAME"
    )
    
    # Logging
    log_level: str = Field("INFO", env="LOG_LEVEL")
    enable_telemetry: bool = Field(True, env="ENABLE_TELEMETRY")
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


# Global settings instance
settings = Settings()