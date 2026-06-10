"""FastAPI service wrapping the Hermes agent.

Endpoints:
  GET  /healthz    — liveness/readiness probe for the load balancer
  POST /v1/agent   — run the agent on a single input
"""

from __future__ import annotations

from fastapi import FastAPI
from pydantic import BaseModel

from .agent import HermesAgent

app = FastAPI(title="Hermes Agent", version="1.0.0")

# One agent instance per process; the Anthropic client is thread-safe for the
# request rates a single Fargate task handles.
_agent = HermesAgent()


class AgentRequest(BaseModel):
    input: str


class AgentResponse(BaseModel):
    output: str
    tool_calls: list[str]
    turns: int


@app.get("/healthz")
def healthz() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/v1/agent", response_model=AgentResponse)
def run_agent(req: AgentRequest) -> AgentResponse:
    result = _agent.run(req.input)
    return AgentResponse(
        output=result.output,
        tool_calls=result.tool_calls,
        turns=result.turns,
    )
