<p align="center"><img src="assets/afk-logo.svg" width="150" alt="AFK AgentForge logo"></p>

<h1 align="center">AFK AgentForge</h1>
<p align="center"><b>A personal AI agent by Ahmad Faraz Khan (AFK), Senior Full-Stack AI Engineer</b></p>
<p align="center">
<img alt="tests" src="https://img.shields.io/badge/tests-45%20passing-brightgreen">
<img alt="python" src="https://img.shields.io/badge/python-3.10%2B-blue">
<img alt="offline" src="https://img.shields.io/badge/runs-offline%20free-purple">
<img alt="license" src="https://img.shields.io/badge/license-source--available%20non--commercial-orange">
</p>
<p align="center">Planner · Researcher · Coder · Reviewer — task-DAG planning, persistent memory,
human approval gates, guardrails, tracing, self-evaluation + repair, signed license tiers,
token-wallet metering. <b>Runs offline deterministically, no API key required.</b></p>

![AFK AgentForge hero](outputs/screenshots/01-hero.png)

**Demo videos:** [LinkedIn presenter demo](outputs/afk-agentforge_presenter_demo_v2.mp4) ·
[Video-pipeline local sample](outputs/video-pipeline/sample-video.mp4)

## Why I built it

Companies need engineers who can **build agents**, not just call an API.
AFK AgentForge is my original, end-to-end agent system: a goal becomes a task
DAG, four agent roles execute it over a message bus with a shared blackboard,
every risky action passes a human approval gate, and a Reviewer verifies
results before anything is delivered.

![Dashboard](outputs/dashboard.png)

## Measured sample run (real numbers)

| Metric | Result |
|---|---|
| Sample task | Analyze 16-row sales CSV + analyst notes → chart + verified report |
| Tasks executed | 8 (Planner/Researcher/Coder/Reviewer) |
| Verified total | **2,134,000** revenue, top region Punjab (grouped total = column sum) |
| Prompt injection in notes | **Flagged by Reviewer, ignored** |
| Self-evaluation score | **1.0** |
| Runtime | **~0.04 s** offline, deterministic, no API key |
| Tests | **45 passing** (`pytest`) |
| Eval harness | **5/5 scored sample tasks** |

![Plan graph](outputs/screenshots/02-plan-graph.png)
![Approvals](outputs/screenshots/03-approvals.png)
![Memory and guardrails](outputs/screenshots/04-memory-guardrails.png)
![Tiers and token wallet](outputs/screenshots/05-tiers-token-wallet.png)
![Verified report](outputs/screenshots/06-report.png)
![Architecture](outputs/architecture.png)
![CLI](outputs/cli.png)

## Architecture

```mermaid
flowchart LR
    Goal --> Planner["Planner: task DAG + replan + delegate"]
    Planner --> Policy["Approval policy gate"]
    Policy --> Researcher & Coder & Reviewer
    Researcher & Coder & Reviewer --> Tools["13 typed tools · MCP-style · sandbox"]
    Tools --> Memory["SQLite memory · audit · checkpoints"]
    Reviewer --> Eval["Self-evaluation + repair loop"]
    Eval --> Report["Verified report + chart"]
```

- **Planner** — goal → task DAG with dependencies, replanning on tool
  failure, subagent delegation, long-horizon checkpoint/resume, scheduler.
- **Tools** — 13 typed, schema-declared tools (files, sandboxed code exec,
  allowlisted shell, web fetch/search, calculator, CSV analysis, SVG charts,
  memory, reports) behind an MCP-style JSON-RPC interface.
- **Memory** — SQLite episodic + semantic keyword retrieval, preferences,
  consolidation of recurring themes, tamper-evident audit log.
- **Guardrails** — prompt-injection detection on tool output, secret
  redaction, path-traversal block, command allowlist. Tool output is data,
  never instructions.
- **Providers** — deterministic offline engine by default; optional
  OpenAI / Gemini / Ollama via environment variables.
- **Skills/plugins** — folder-based skills (`skills/`), including
  **Video Pipeline**: “make a video for me” → script, scenes, generation
  prompts, voiceover, subtitles, thumbnail brief, edit plan, upload pack.
  Styles: `cartoon` | `photoreal` | `cinematic`
  (`plan_video(..., style="cartoon")`). Two paths, shown clearly before
  approval: **Free Local** (templates + FFmpeg animation, 0 credits,
  not photoreal; cartoon style renders a real simple animated 2D
  cartoon locally — drawn character/scene shapes moving across frames,
  burned captions, no generated-clip quota) vs **Premium Cinematic**
  (top photoreal video-generation model via customer key or Ahmad
  subscription credits — character/costume/lighting consistency sheets,
  scene sequence + QC reject, Hindi/Urdu/English voices, suspense
  thumbnail, 4K vertical upscale master; cost in credits shown first).
  Honest note: photoreal clip generation needs a generation model/API/GPU
  or paid credits — it is not magically free. The local cartoon is simple
  2D animation; high-quality cartoon/cinematic needs a generation
  model/API/GPU or paid credits via the Premium route.

## Access model — owner free, customers via Ahmad

- **Owner mode (Ahmad Faraz Khan): unlimited, totally free** — local-first
  deterministic tools + local open-weight models via Ollama. No paid API
  required, no payment anywhere by Ahmad. Honest note: cloud LLM inference
  is never truly free; the free path is local models + tools, with a
  quality/hardware trade-off.
- **Customers only via Ahmad:** subscription OR token credits OR a login
  issued by Ahmad (`tools/admin.py`: issue, top-up, suspend/revoke, set
  expiry). Token wallet metered per task/step, balance checked before
  every run. No free customer tier beyond the limited demo sample task.
- **Tiers (customers pay Ahmad; owner Ahmad pays $0):** locked demo
  sample $0 · Pro $14.99/mo worldwide (Pakistan PKR 2,999/mo, India
  ₹999/mo regional) · Team $19.99/user/mo. Cloud-model usage is via
  token credits or the customer's own key, so subscription margin is
  protected. Pricing set 2026-12-18 below the ~$20 industry standard. Ed25519-signed license keys verified offline;
  feature gates enforced in code; expired/trial keys downgrade to Free
  with a clear upgrade message. See [COMMERCIAL.md](COMMERCIAL.md).
- **License:** source-available, non-commercial ([LICENSE](LICENSE)).
  Commercial use requires a license from Ahmad Faraz Khan. Honest note:
  open code can be copied — protection is license terms + private Pro
  modules/hosted AFK Cloud + the AFK brand (standard open-core).

## Continuous improvement roadmap

The agent stays with Ahmad and improves over time: opt-in trace
collection → eval harness gate → LoRA fine-tune scaffold → versioned
model registry (`finetune/`). Honest status: scaffold + roadmap, not yet
fine-tuned; the current planner is deterministic + optional LLM providers.

## Quick start

### Linux / macOS
```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python -m agentforge.cli demo        # sample task end-to-end
.venv/bin/python -m agentforge.cli eval        # scored eval harness
.venv/bin/python -m pytest tests -q            # 45 tests
.venv/bin/uvicorn agentforge.web:app --port 8000   # premium dashboard
```

### Windows PowerShell
```powershell
py -m venv .venv
.venv\Scripts\pip install -r requirements.txt
.venv\Scripts\python -m agentforge.cli demo
.venv\Scripts\python -m pytest tests -q
.venv\Scripts\uvicorn agentforge.web:app --port 8000
```

Owner mode (Ahmad): set `AFK_OWNER_MODE=1`. Optional LLM:
`AFK_LLM_PROVIDER=openai|gemini|ollama` with your own key/host.
MCP-style server: `python -m agentforge.mcp_server` (JSON-RPC over stdio).

## Honest limitations

- Offline planner is rule-based decomposition; open-ended goals improve
  with an LLM provider (your key, your cost) or local Ollama models.
- Web search is keyless best-effort with graceful offline results.
- License verification is offline Ed25519; a real public key must be
  embedded before selling (`tools/keygen.py`, private key never committed).
- AFK Cloud (activation/metering/Stripe) is a documented stub, not live.
- Fine-tuning is a scaffold + roadmap, not a trained adapter yet.

## Author

**Ahmad Faraz Khan (AFK)** · Senior Full-Stack AI Engineer ·
Innovative AI Agent Provider · Contact Ahmad for access.
GitHub: https://github.com/AhmadFarazKha ·
LinkedIn: https://www.linkedin.com/in/ahmad-faraz-khan-803394172

**Topics:** `ai-agent` `agentic-ai` `multi-agent` `llm` `mcp` `planner`
`tool-use` `human-in-the-loop` `guardrails` `fastapi` `python`
`automation` `video-pipeline` `afk-agentforge`


## Public showcase + locked demo

This public repository is the showcase and locked demo core of AFK
AgentForge. Run the demo sample with `python demo.py` — it plans the
sample sales-analysis task, passes it through an approval gate, and
delivers a verified report. The full production agent, premium video
pipeline, cloud/login/billing and admin tooling are private and
available only through Ahmad Faraz Khan (AFK): contact Ahmad for
access. See COMMERCIAL.md for pricing and FEATURES.md for the
25-task gallery with honest status badges.
