# Azure AI Agent Framework with MCP Demo

This project demonstrates integration of Azure AI Agents with local Model Context Protocol (MCP) servers, showing both agent-level and run-level tool configuration patterns.

## Prerequisites

- Python 3.10 or higher
- Azure CLI installed and authenticated
- Azure AI Projects resource
- Valid Azure subscription

## Setup

1. Clone this repository
2. Create and activate a virtual environment:
   ```cmd
   python -m venv azure-agent-env
   azure-agent-env\Scripts\activate
   ```

3. Install dependencies:
   ```cmd
   pip install -r requirements.txt
   ```

4. Configure Azure authentication:
   ```cmd
   az login
   ```

## Project Structure

```
DemoMCPAgent/
├── azure_ai_with_local_mcp.py  # Main demo script
├── requirements.txt            # Python dependencies
├── README.md                  # This file
├── .env.example               # Environment variables template
├── .gitignore                 # Git ignore file
├── azure-agent-env/           # Virtual environment (not tracked)
├── config/                    # Configuration files
│   └── settings.py            # Application settings
├── src/                       # Source code
│   ├── __init__.py
│   ├── agents/                # Agent definitions
│   │   ├── __init__.py
│   │   └── docs_agent.py      # Documentation agent
│   ├── tools/                 # Custom tools
│   │   ├── __init__.py
│   │   └── mcp_tools.py       # MCP tool utilities
│   └── utils/                 # Utility functions
│       ├── __init__.py
│       └── azure_helpers.py   # Azure utility functions
└── examples/                  # Example scripts
    ├── __init__.py
    ├── basic_chat.py          # Basic chat example
    └── advanced_mcp.py        # Advanced MCP example
```

## Usage

Run the main demo:
```cmd
python azure_ai_with_local_mcp.py
```

## Environment Variables

Copy `.env.example` to `.env` and configure:

```env
# Azure Configuration
AZURE_CLIENT_ID=your_client_id
AZURE_CLIENT_SECRET=your_client_secret
AZURE_TENANT_ID=your_tenant_id
AZURE_SUBSCRIPTION_ID=your_subscription_id

# Azure AI Projects
AZURE_AI_PROJECT_CONNECTION_STRING=your_connection_string

# MCP Server Configuration
MCP_SERVER_URL=https://learn.microsoft.com/api/mcp
```

## Features

- **Agent-level tool configuration**: Tools defined when creating the agent
- **Run-level tool configuration**: Tools provided when running queries
- **Model Context Protocol (MCP) integration**: Connect to external MCP servers
- **Azure AI integration**: Uses Azure AI Projects and Azure CLI authentication
- **Async support**: Full async/await support for better performance

## Examples

### Basic Agent Chat
```python
from src.agents.docs_agent import create_docs_agent

async def main():
    agent = await create_docs_agent()
    response = await agent.run("How to create an Azure storage account?")
    print(response)
```

### Custom MCP Tools
```python
from src.tools.mcp_tools import create_custom_mcp_tool

tool = create_custom_mcp_tool("Custom MCP", "https://your-mcp-server.com")
```

## License

MIT License - see LICENSE file for details.