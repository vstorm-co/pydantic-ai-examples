---
title: Examples Overview
---

# Examples Overview

Work through these examples in order to progressively learn PydanticAI — each one builds on concepts from the previous.

## Learning Path

<div class="grid cards" markdown>

-   **1. [Direct Model Requests](direct-model-request.md)**

    ---

    Understand basic LLM API calls without agents.

    :material-signal-cellular-1: Beginner

-   **2. [Temperature](temperature.md)**

    ---

    Control model output randomness and creativity.

    :material-signal-cellular-1: Beginner

-   **3. [Reasoning Effort](reasoning-effort.md)**

    ---

    Tune reasoning depth for speed vs accuracy trade-offs.

    :material-signal-cellular-1: Beginner

-   **4. [Basic Sentiment](basic-sentiment.md)**

    ---

    Learn structured outputs with Pydantic models and Literal types.

    :material-signal-cellular-2: Intermediate

-   **5. [Dynamic Classification](dynamic-classification.md)**

    ---

    Generate classification schemas at runtime with `create_model()`.

    :material-signal-cellular-2: Intermediate

-   **6. [Bielik (Local Models)](bielik.md)**

    ---

    Run local models with Ollama, use tools and multi-turn conversations.

    :material-signal-cellular-2: Intermediate

-   **7. [History Processor](history-processor.md)**

    ---

    Manage conversation history, filtering, persistence, and context windows.

    :material-signal-cellular-3: Advanced

-   **8. [OCR Parsing](ocr-parsing.md)**

    ---

    Extract structured data from PDFs with schema validation and async processing.

    :material-signal-cellular-3: Advanced

</div>

## Optional exercise with a filtered MCP tool

Use `TestModel` to call a real local tool without a model API key. From the repository root, run the example with Python 3.13+, uv and Node.js 24 with npm.

```bash
cd filtered_mcp
npm exec --yes --ignore-scripts --package=sato-agent@0.8.0 -- uv run --no-project filtered_mcp.py
```

The example uses `MCPToolset.filtered()` to expose one lookup and checks the model's visible tools. Try changing the final text in `TestModel`. The network shortlist stays the same because Pydantic validates the tool's actual return value from the message history.
