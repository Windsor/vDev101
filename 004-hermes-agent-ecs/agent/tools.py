"""Tool surface for the Hermes agent.

Each tool is two things:

1. A plain Python callable that does the work and returns a string.
2. An entry in ``TOOL_SCHEMAS`` describing it to Claude (name, description,
   JSON-Schema input).

To add a client's real integration, drop a function here, register it in
``TOOL_REGISTRY``, and add its schema to ``TOOL_SCHEMAS``. Nothing else in the
agent loop needs to change.

Tool descriptions are prescriptive about *when* to call the tool, which gives
recent Claude models a meaningfully higher should-call rate.
"""

from __future__ import annotations


def add(a: int, b: int) -> str:
    """Example tool: add two integers."""
    return str(a + b)


def get_weather(location: str) -> str:
    """Example tool: stand-in for a real weather API.

    Replace the body with a real HTTP call to the client's weather provider.
    """
    return f"It is 22°C and clear in {location} (stub data — wire up a real API)."


# Maps tool name -> callable. The agent loop dispatches on this.
TOOL_REGISTRY = {
    "add": add,
    "get_weather": get_weather,
}

# Tool definitions sent to the Claude API. Keep names in sync with TOOL_REGISTRY.
TOOL_SCHEMAS = [
    {
        "name": "add",
        "description": (
            "Add two integers and return the sum. Call this whenever the user "
            "asks for an exact arithmetic result rather than estimating."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "a": {"type": "integer", "description": "First addend"},
                "b": {"type": "integer", "description": "Second addend"},
            },
            "required": ["a", "b"],
        },
    },
    {
        "name": "get_weather",
        "description": (
            "Get the current weather for a location. Call this whenever the "
            "answer depends on current conditions; do not guess from memory."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "location": {
                    "type": "string",
                    "description": "City name, e.g. 'Tokyo' or 'Austin, TX'",
                },
            },
            "required": ["location"],
        },
    },
]


def run_tool(name: str, tool_input: dict) -> tuple[str, bool]:
    """Dispatch a tool call. Returns ``(result_text, is_error)``."""
    fn = TOOL_REGISTRY.get(name)
    if fn is None:
        return f"Unknown tool: {name}", True
    try:
        return fn(**tool_input), False
    except Exception as exc:  # surface the error back to the model, don't crash
        return f"Tool '{name}' failed: {exc}", True
