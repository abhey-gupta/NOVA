import os
from google.adk.tools.mcp_tool.mcp_toolset import MCPToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from mcp import StdioServerParameters

# TARGET_FOLDER_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../mcp_dir")

brave_search_mcp = MCPToolset(
    connection_params=StdioConnectionParams(
        server_params=StdioServerParameters(
            command='npx',
            args=[
                "-y",
                "@brave/brave-search-mcp-server",
                "--transport",
                "stdio"
            ],
            env={"BRAVE_API_KEY": "BSApdeGrIdKywjKRDoZNR6XByn8lmQt"}
        )
    )
)