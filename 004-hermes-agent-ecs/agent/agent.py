"""The Hermes agent: a manual Claude agentic loop with a pluggable tool surface.

We use the manual loop (rather than the SDK's beta tool runner) so the control
flow is fully visible and easy to customize per client — log every tool call,
gate destructive actions, add human-in-the-loop, etc.
"""

from __future__ import annotations

import os
from dataclasses import dataclass, field

import anthropic

from .tools import TOOL_SCHEMAS, run_tool

MODEL = os.environ.get("HERMES_MODEL", "claude-opus-4-8")
EFFORT = os.environ.get("HERMES_EFFORT", "high")  # low | medium | high | xhigh | max
MAX_TOKENS = int(os.environ.get("HERMES_MAX_TOKENS", "16000"))
MAX_TURNS = int(os.environ.get("HERMES_MAX_TURNS", "12"))

SYSTEM_PROMPT = (
    "You are Hermes, a focused operations agent. Use the available tools when "
    "they would improve accuracy. Be concise: answer the user's question "
    "directly, and only narrate when you find something, change direction, or "
    "hit a blocker. For minor choices, pick a reasonable option and note it "
    "rather than asking."
)


@dataclass
class AgentResult:
    output: str
    tool_calls: list[str] = field(default_factory=list)
    turns: int = 0


class HermesAgent:
    """A reusable agent instance. Construct once, call ``run`` per request."""

    def __init__(self, client: anthropic.Anthropic | None = None) -> None:
        # Resolves ANTHROPIC_API_KEY from the environment (injected from
        # Secrets Manager in the ECS task definition).
        self.client = client or anthropic.Anthropic()

    def run(self, user_input: str) -> AgentResult:
        messages: list[dict] = [{"role": "user", "content": user_input}]
        tool_calls: list[str] = []

        for turn in range(1, MAX_TURNS + 1):
            response = self.client.messages.create(
                model=MODEL,
                max_tokens=MAX_TOKENS,
                system=SYSTEM_PROMPT,
                thinking={"type": "adaptive"},
                output_config={"effort": EFFORT},
                tools=TOOL_SCHEMAS,
                messages=messages,
            )

            if response.stop_reason != "tool_use":
                text = next(
                    (b.text for b in response.content if b.type == "text"), ""
                )
                return AgentResult(output=text, tool_calls=tool_calls, turns=turn)

            # Record the assistant turn (including tool_use blocks) verbatim.
            messages.append({"role": "assistant", "content": response.content})

            # Execute every tool the model requested and return all results.
            results = []
            for block in response.content:
                if block.type != "tool_use":
                    continue
                tool_calls.append(block.name)
                output, is_error = run_tool(block.name, block.input)
                results.append(
                    {
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": output,
                        "is_error": is_error,
                    }
                )
            messages.append({"role": "user", "content": results})

        return AgentResult(
            output="Stopped: hit the maximum number of tool-use turns.",
            tool_calls=tool_calls,
            turns=MAX_TURNS,
        )
