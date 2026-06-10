# Agent Deployment Sprint — Service Offer

> A productized, fixed-scope service built on the `hermes-agent-ecs` template.
> This doc is two things: the one-pager you send a prospect, and the playbook
> for landing your first two clients. Edit the bracketed bits and ship it.

---

## The one-pager (this is what the client reads)

### Get a Claude agent running in your own AWS account — in two weeks, fixed price.

Most teams that want an "AI agent" stall in the same place: a prototype works on
someone's laptop, but getting it into production — secure, logged, deployable,
in *their* cloud — drags on for months. I do exactly that, on a fixed scope and
a fixed price, so you skip the drag.

**What you get:**

- A working Claude-powered agent deployed on **AWS ECS Fargate in your account** —
  containerized, behind a load balancer, with CloudWatch logging and
  least-privilege IAM.
- Your API keys in **AWS Secrets Manager**, never in the image or in code.
- **One to three custom tools** wired to your systems (an internal API, a
  database lookup, a ticketing system — whatever the agent needs to be useful).
- **Infrastructure as code** (Terraform) you own outright — redeploy, modify, or
  hand to your team anytime.
- A **30-minute handoff walkthrough** + a written runbook (deploy, view logs,
  roll back, update the agent).

**Timeline:** 2 weeks from kickoff.
**Price:** **$8,000**, fixed. Half on kickoff, half on handoff.
**Guarantee:** if it's not deployed and responding to requests in your account
by the end of week 2, you don't pay the second half.

**What's explicitly *not* included** (so there are no surprises):
multi-tenant SaaS, autoscaling, a custom UI, model fine-tuning, or ongoing
operation. Those are separate — see the retainer below.

**After the sprint (optional):** **Agent Care** retainer — I keep it running,
patched, and improving. **$1,500/month**, cancel anytime.

— [Your name] · [email] · [link to a 2-min demo video or this repo]

---

## Pricing rationale (for you, not the client — delete before sending)

- You bill ~$220k/yr ≈ **$110–150/hr** equivalent. An $8k sprint at ~40–50 hours
  of real work is roughly your hourly rate **with no discount for fixed-price
  risk** — and the template means most of those hours are already done. Repeat
  delivery is where it gets profitable: the second sprint takes you half the time
  for the same price.
- **Don't price by the hour.** Fixed price is what makes this a product instead
  of a job — it's how you decouple income from hours. The client buys an outcome.
- **$8k is the floor for a credible B2B engagement**, not a ceiling. SMBs with a
  real use case pay it without blinking; if a prospect balks at $8k, they're not
  your client. You can go to $12–15k once you have two references.
- **The retainer is the actual prize.** Three retainer clients at $1.5k/mo is
  $54k/yr of recurring, low-touch income — *that's* the time-multiplier, not the
  one-off sprint. Optimize the sprint to convert into a retainer.

---

## How to land the first two clients

You don't need an audience, ads, or a funnel. You need ~20 honest conversations.
First two clients almost always come from your existing network and warm-adjacent
outreach — not cold.

### Step 1 — Make the proof undeniable (½ day)
Record a **2-minute screen demo**: type a question, show the agent calling a tool
and answering, then show the AWS console — the running ECS service, the logs.
"Here's an agent in production, deployed in 2 weeks." Host it unlisted on Loom/
YouTube. This replaces a sales pitch — it *shows* the thing most people only
promise.

### Step 2 — Write the warm list (1 hour)
List **20 people** who either (a) run or work at a company that has mentioned
wanting "AI" / automation, or (b) could introduce you to one. Ex-colleagues,
your current client's network, founders you know, agency owners, that one CTO
from a meetup. You're not selling to all 20 — you're starting conversations.

### Step 3 — Send the warm message (this is the script)
Not a pitch. An offer of value + a soft ask:

> Hey [name] — I've been deploying Claude agents into production for clients
> (in their own AWS, secure, the whole thing). I put together a fixed-scope
> 2-week version of it. Not pitching you — but do you know anyone whose team has
> been talking about "doing something with AI" and getting stuck past the demo
> stage? Happy to show them a 2-min video of one running. No pressure either way.

The "do you know anyone" framing removes pressure and triples your reach — people
who don't need it themselves will forward it.

### Step 4 — On the call, diagnose, don't pitch
When someone bites, the call has one job: find a **specific, painful, bounded**
task their agent could do. "Triage inbound support tickets." "Answer questions
over our internal docs." "Draft first-pass responses to RFPs." If you can name
the one task and the one tool it needs, you can quote the sprint on the spot.
If you can't find a bounded task, it's not ready — say so and stay friendly.
That honesty is why they'll come back.

### Step 5 — Close with low friction
Send the one-pager (top of this doc) + the demo link + a one-line scope of
*their* specific agent. Offer the kickoff date. The fixed price and the
"don't pay if it's not deployed" guarantee do the closing — they remove the
risk that makes people hesitate.

### Realistic math
~20 warm messages → ~6–8 replies → ~3–4 calls → **1–2 clients.** That's the
whole game for the first round. Do it again next month with referrals from the
first two, and you're no longer hunting — they're coming to you.

---

## A note on the anxiety, since it's the real bottleneck

This offer is deliberately built to be **low-anxiety to sell**: you're not
cold-calling, not doing live demos under pressure, not persuading a roomful of
skeptics. You send an async video and a one-pager; the work speaks. And the
"do you know anyone" framing means most of your outreach isn't even asking for
yourself. If a call still feels heavy, remember the diagnosis frame — you're not
performing, you're just helping someone figure out if a bounded task fits. That's
a conversation, not a pitch.
