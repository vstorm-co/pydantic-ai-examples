# Testing a Filtered MCP Tool

How do you check which tools an agent can see without making a model request? Use `TestModel` to call a real local MCP server, then validate the tool result with Pydantic.

## Running

Use Python 3.13+, uv and Node.js 24 with npm. Run these commands from the repository root.

```bash
cd filtered_mcp
npm exec --yes --ignore-scripts --package=sato-agent@0.8.0 -- uv run --no-project filtered_mcp.py
```

npm makes the pinned server available on the script's PATH. The inline dependencies let uv run the script without syncing the project. The first run downloads packages. The lookup runs locally with a temporary profile and needs no API key or wallet.

## Output

```text
Swaps and x402: base, arbitrum, polygon, solana
```

The list contains networks where this server version reports support for both token swaps and x402 API payments. For example, BNB Chain supports swaps but lacks x402 support in this release. The example only reads capabilities.

## What to try

The `override_allow_model_requests(False)` context disables provider requests during the run. The local tool still executes.

- Inspect `model.last_model_request_parameters.function_tools` to see how `MCPToolset.filtered()` limits the model's choices. The server also starts with `--read-only`.
- Change `custom_output_text`. The shortlist stays the same because the data comes from a `ToolReturnPart` in `result.new_messages()`.
- Require swaps alone in `shortlist()` and compare the networks. `StrictBool` ensures that a string like `"false"` cannot accidentally count as support.
