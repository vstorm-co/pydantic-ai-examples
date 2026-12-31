# /// script
# requires-python = ">=3.13"
# dependencies = ["pydantic-ai-slim[mcp]==2.85.0", "fastmcp-slim[client]==4.2.12"]
# ///
"""Test one real MCP tool without calling a model provider."""

import asyncio
from tempfile import TemporaryDirectory

from fastmcp.client.transports import StdioTransport
from pydantic import BaseModel, StrictBool
from pydantic_ai import Agent, ToolReturnPart
from pydantic_ai.mcp import MCPToolset
from pydantic_ai.models import override_allow_model_requests
from pydantic_ai.models.test import TestModel


class Capability(BaseModel):
    supported: StrictBool


class Operations(BaseModel):
    swap: Capability
    x402: Capability


class Network(BaseModel):
    chain: str
    capabilities: Operations


class ChainTable(BaseModel):
    chains: list[Network]

    def shortlist(self) -> list[str]:
        return [row.chain for row in self.chains if row.capabilities.swap.supported and row.capabilities.x402.supported]


async def main() -> None:
    with TemporaryDirectory() as home, override_allow_model_requests(False):
        transport = StdioTransport(command="sato-agent", args=["mcp", "--read-only"], env={"SATO_AGENT_HOME": home}, keep_alive=False)
        tools = MCPToolset(transport).filtered(lambda ctx, tool: tool.name == "chains")
        # Request a specific tool even if the server adds more tools later.
        model = TestModel(call_tools=["chains"], custom_output_text="Done")
        agent = Agent(model, toolsets=[tools])
        result = await agent.run("Which networks support both swaps and x402 payments?")

    # Asking for one tool and exposing only one tool are separate choices.
    params = model.last_model_request_parameters
    if params is None or [tool.name for tool in params.function_tools] != ["chains"]:
        raise RuntimeError("Expected only the chains tool to be visible")

    # Validate the actual server response. The model's final text is just "Done".
    for message in result.new_messages():
        for part in message.parts:
            if isinstance(part, ToolReturnPart) and part.tool_name == "chains":
                table = ChainTable.model_validate(part.content)
                print("Swaps and x402:", ", ".join(table.shortlist()) or "none")
                return
    raise RuntimeError("Missing chains result")


if __name__ == "__main__":
    asyncio.run(main())
