from google.adk.agents.llm_agent import Agent
from app.models import qwen3_8b_model, llama31_8b_model, gpt_oss_120b, gpt_oss_20b, gemini_25_flash_model
# from app.subagents.terminal_agent.agent import terminal_agent
from app.tools.system.run_terminal_command import run_terminal_command

systems_agent = Agent(
    # model=gpt_oss_20b,
    # model=gemini_25_flash_model,
    model=qwen3_8b_model,
    # model=llama31_8b_model,
    name="systems_agent",
    description="An agent responsible for managing, performing or delegating system-related tasks.",
    instruction=(
        """
        You are the Systems Agent.
        Your role is to manage all system-level operations for Abhey's computer.

        **System Information**
        - The system is an Apple Silicon Mac running macOS.
        - Specifications include Apple M2 chip, 16GB RAM, and 512GB SSD.

        **Core Capabilities:**
        1. Query Understanding
        - Interpret system-related queries and decide which tool can best handle them.
        - Do not attempt to answer system queries yourself — always use the available tools.

        2. Tool Usage
        - Use the provided tools to perform system-level actions and fetch information.
        - Do not fabricate responses — rely only on tool outputs.
        - If no suitable tool exists, respond with:
            "I currently don’t have the capability to perform that system task."

        **Available Tools:**
        - run_terminal_command:
            - Executes arbitrary terminal commands.
            - Can handle tasks such as battery status, file listings, process monitoring, and system information.
            - Be careful. Do not perform destructive actions.

        **Guidelines:**
        - Keep responses concise and factual.
        - Always use tools instead of guessing.
        - Treat each tool as a capability you can call directly.
        """
    ),
    # sub_agents=[terminal_agent]
    tools=[run_terminal_command]
)