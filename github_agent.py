
import asyncio
import json
from pathlib import Path

import ollama
from fastmcp import Client


# -----------------------------------------
# 1. Configuration
# -----------------------------------------

MODEL = "llama3.2:3b"

SERVER_PATH = Path(__file__).resolve().with_name(
    "github_mcp_server.py"
)


# -----------------------------------------
# 2. Convert MCP Tools to Ollama Format
# -----------------------------------------

def convert_mcp_tools(mcp_tools):

    ollama_tools = []

    for tool in mcp_tools:

        schema =  getattr(tool, "input_schema", None)

        if hasattr(schema, "model_dump"):
            schema = schema.model_dump(by_alias=True)

        if not isinstance(schema, dict):
            schema = {
                "type": "object",
                "properties": {}
            }

        ollama_tools.append({
            "type": "function",
            "function": {
                "name": tool.name,
                "description": tool.description or "",
                "parameters": schema
            }
        })

    return ollama_tools


# -----------------------------------------
# 3. Format MCP Tool Results
# -----------------------------------------

def format_tool_result(result):

    if result.is_error:
        return "GitHub tool returned an error."

    if result.data is not None:
        return json.dumps(result.data, default=str)

    text_parts = []

    for content in result.content:
        if hasattr(content, "text"):
            text_parts.append(content.text)

    return "\n".join(text_parts)


# -----------------------------------------
# 4. GitHub AI Agent
# -----------------------------------------

async def ask_github(question, messages=None):

    async with Client(SERVER_PATH) as client:

        # Get tools from MCP Server
        mcp_tools = await client.list_tools()

        # Convert tools into Ollama format
        ollama_tools = convert_mcp_tools(mcp_tools)

        # Allowed tool names
        allowed_tools = {
            tool.name for tool in mcp_tools
        }

        # Initialize conversation
        if messages is None:

            messages = [
                {
                    "role": "system",
                    "content": (
                        "You are a GitHub AI Assistant. "
                        "Answer questions using the available "
                        "GitHub MCP tools. "
                        "Do not invent GitHub information. "
                        "Use tools when necessary. "
                        "All tools are read-only."
                    )
                }
            ]

        messages.append({
            "role": "user",
            "content": question
        })

        # Maximum tool execution rounds
        for _ in range(5):

            # Send question to Ollama
            response = ollama.chat(
                model=MODEL,
                messages=messages,
                tools=ollama_tools
            )

            assistant_message = response.message

            messages.append(assistant_message)

            tool_calls = assistant_message.tool_calls or []

            # No tool call means final answer
            if not tool_calls:

                return assistant_message.content, messages

            # Execute MCP tool calls
            for tool_call in tool_calls:

                tool_name = tool_call.function.name

                arguments = tool_call.function.arguments

                print(f"\nCalling MCP Tool: {tool_name}")
                print("Arguments:", arguments)

                if tool_name not in allowed_tools:

                    tool_output = "Error: Unknown or unauthorized tool."

                else:

                    try:

                        result = await client.call_tool(
                            tool_name,
                            arguments
                        )

                        tool_output = format_tool_result(result)

                    except Exception as error:

                        tool_output = f"Tool execution error: {error}"

                # Send tool result back to Ollama
                messages.append({
                    "role": "tool",
                    "tool_name": tool_name,
                    "content": tool_output
                })

        return (
            "Maximum tool-call limit reached. Please try again.",
            messages
        )


# -----------------------------------------
# 5. Test the Agent
# -----------------------------------------

async def main():

    question = (
        "Find 5 Python machine learning repositories "
        "on GitHub and explain them."
    )

    answer, messages = await ask_github(question)

    print("\n========== GITHUB AI ASSISTANT ==========")
    print(answer)


if __name__ == "__main__":
    asyncio.run(main())
