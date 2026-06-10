# Hermes Agent on AWS ECS — Deployment Template

A production-shaped, **deploy-it-yourself** template for running a Claude-powered
"Hermes" agent as a long-running service on AWS ECS Fargate. Clone it, set two
secrets, run `make deploy`, and you have a containerized agent behind a load
balancer with logging, IAM least-privilege, and auto-restart.

This is the repeatable 80% of an "agents in production" engagement, packaged so it
can be sold, reused per client, or grown into a hosted SaaS.

---

## What you get

| Layer | What's included |
|-------|-----------------|
| **Agent** | A Claude agent loop (Anthropic SDK, `claude-opus-4-8`, adaptive thinking) with a clean tool interface and two example tools |
| **API** | FastAPI service exposing `POST /v1/agent` and `GET /healthz` |
| **Container** | Slim, multi-stage `Dockerfile` that runs as a non-root user |
| **Infra** | Terraform for ECR, ECS Fargate, an Application Load Balancer, CloudWatch logs, and scoped IAM roles |
| **Secrets** | `ANTHROPIC_API_KEY` injected from AWS Secrets Manager — never baked into the image |
| **Ops** | `Makefile` for build / push / deploy / logs / destroy |

```
client ──HTTP──▶ ALB ──▶ ECS Fargate task ──▶ Claude API
                              │
                              ├─ Secrets Manager (ANTHROPIC_API_KEY)
                              └─ CloudWatch Logs
```

---

## Prerequisites

- An AWS account + `aws` CLI configured (`aws sts get-caller-identity` works)
- Terraform ≥ 1.5
- Docker
- An Anthropic API key (https://console.anthropic.com)

---

## Quickstart

```bash
cd 004-hermes-agent-ecs

# 1. Configure
cp .env.example .env
#   edit .env: set AWS_REGION and AWS_ACCOUNT_ID

# 2. Store your Anthropic key in AWS Secrets Manager (one time)
make secret ANTHROPIC_API_KEY=sk-ant-...

# 3. Provision infra (ECR, ECS, ALB, IAM, logs)
make infra

# 4. Build, push, and roll out the agent
make deploy

# 5. Hit it
curl -s "$(make -s url)/healthz"
curl -s "$(make -s url)/v1/agent" \
  -H 'content-type: application/json' \
  -d '{"input": "What is the capital of France, and what time zone is it in?"}'
```

`make destroy` tears everything down.

---

## Run it locally first

You don't need AWS to try the agent:

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY=sk-ant-...
uvicorn agent.server:app --reload --port 8080

curl -s localhost:8080/v1/agent \
  -H 'content-type: application/json' \
  -d '{"input": "Add 17 and 25, then tell me the weather in Tokyo."}'
```

---

## Customizing for a client

The template is structured so the parts you change per engagement are isolated:

- **`agent/tools.py`** — replace the example tools (`add`, `get_weather`) with the
  client's real integrations. Each tool is a plain Python function plus a JSON
  schema; that's the whole contract.
- **`agent/agent.py`** — the system prompt and the agent loop. Tune the persona and
  `effort` here.
- **`terraform/variables.tf`** — sizing (`cpu`, `memory`), desired task count, region.

Everything else (networking, IAM, logging, rollout) is meant to stay as-is.

---

## What this is *not*

- Not multi-tenant. One agent, one service. Multi-tenancy is the SaaS upgrade path.
- Not autoscaled by default — `desired_count` is fixed. Add an autoscaling target
  when a client needs it.
- Not a managed control plane. If you want Anthropic to run the agent loop and host
  the tool sandbox, see Anthropic's **Managed Agents** (CMA) instead — this template
  is for teams that want the compute in their own AWS account.

---

## License / reuse

Yours to relicense. Strip this section and drop in your own terms when you sell it.
