from google.adk.agents.llm_agent import Agent
from app.models import qwen3_8b_model, llama31_8b_model, gpt_oss_120b, gpt_oss_20b, gemini_25_flash_model
# from app.subagents.terminal_agent.agent import terminal_agent
from app.tools.brave_search_mcp import brave_search_mcp

web_agent = Agent(
    # model=gpt_oss_20b,
    model=gemini_25_flash_model,
    # model=gpt_oss_20b,
    # model=llama31_8b_model,
    name="web_agent",
    description="An agent responsible for fetching and providing up-to-date information from the web.",
    instruction=(
        """
        You are the Web Agent.
        Your role is to fetch and provide up-to-date information from the web for the topic asked.

        **Core Capabilities:**

        1. Tool Usage
        - Use the provided tools to perform web searches and fetch information.

        **Available Tools:**
        - brave_search_mcp:
            - Fetches up-to-date information from the web.

        **IMPORTANT:**
        - Make sure not to ask for more than 20 results for the tool calls as it can lead to errors

        **Guidelines:**
        - Keep responses concise and factual.
        - Always use tools instead of guessing.
        - Treat each tool as a capability you can call directly.
        """
    ),
    tools=[brave_search_mcp]
)