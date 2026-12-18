# AFK AgentForge — Commercial Licensing & Pricing

**AFK AgentForge** is an original personal AI agent by
**Ahmad Faraz Khan (AFK), Senior Full-Stack AI Engineer**.
Open-core: the public core is source-available for personal/evaluation
use (see LICENSE). Commercial use requires a license from Ahmad.

## Tiers (set 2026-12-18 — customers pay Ahmad; Ahmad pays $0)

| | Free | Pro | Team / Enterprise |
|---|---|---|---|
| Price | $0 locked sample only | $14.99/month worldwide; Pakistan PKR 2,999/month, India ₹999/month regional | $19.99/user/month |
| Tasks per run | 10 | 200 | 1,000 |
| Runs/day | 20 | unlimited local | unlimited |
| Multi-agent (Planner/Researcher/Coder/Reviewer) | yes | yes | yes |
| Tools | core 9 | all 13 incl. code exec + web | all |
| Subagent delegation | — | yes | yes |
| Scheduling / background jobs | — | yes | yes |
| Skills / plugins | — | yes | yes |
| Audit export + custom policies | — | custom policy | yes |
| AFK branding watermark in reports | yes | removed | removed |
| Support | community | email | priority + onboarding |

Pricing rationale (checked 2026-12-18): the industry standard personal
AI plan is ~$20/month worldwide (ChatGPT Plus / Claude Pro / Google AI
Pro / Manus Pro), Genspark Plus is $24.99/month, and team seats run
$20–$40/user/month; in Pakistan standard plans show PKR 4,900–5,700/month
and in India ₹1,950–1,999/month. AFK AgentForge deliberately prices a
little below that standard to break the competition, while cloud-model
usage stays metered through token credits or the customer's own API key
so a low subscription never becomes a loss for Ahmad. Annual option:
Pro $149/year worldwide.

## Running costs (honest)
- Local deterministic mode: **free to run**, no API key, fully offline.
- Optional LLM providers (OpenAI/Gemini/Ollama): you pay your own API
  usage with your own key, OR use the hosted AFK Cloud subscription
  (activation + metering, see agentforge/cloud.py design) where usage
  is billed through Ahmad's hosted service.

## How licensing works
- License keys are Ed25519-signed and verified **offline** in code
  (agentforge/licensing.py). Keys carry tier, user, expiry, optional
  machine binding, and trial flags. Expired/trial keys downgrade to
  Free with a clear upgrade message — never a hard crash.
- Ahmad issues keys with tools/keygen.py. The private signing key is
  never committed to this repository.
- Honest note: open code can be copied. Protection here is the license
  terms + private Pro modules/hosted AFK Cloud + the AFK brand — the
  standard open-core model, not DRM.

## Buy / commercial license
Contact Ahmad Faraz Khan (AFK) via LinkedIn:
https://www.linkedin.com/in/ahmad-faraz-khan-803394172

## Owner mode (Ahmad Faraz Khan)
Ahmad runs AFK AgentForge **unlimited and totally free**: local-first
deterministic tools + local open-weight models via Ollama (small-model
routing, caching, offline). No paid API required, no payment anywhere
by Ahmad (`AFK_OWNER_MODE=1`). Honest note: cloud LLM inference is
never truly free — the free path is local models + tools, with a
quality/hardware trade-off.

## Customer access — only via Ahmad
Customers get access **only through Ahmad**: subscription OR token
credits OR a login issued by Ahmad (`tools/admin.py`: issue, top-up,
suspend/revoke, set expiry). Token wallet is metered per task/step,
balance checked before every run; insufficient balance blocks with a
contact-Ahmad message. No free customer tier beyond the limited demo
sample task.

## Continuous improvement
The agent stays with Ahmad: opt-in trace collection, eval harness,
LoRA fine-tune scaffold and a versioned model registry
(`finetune/`) — roadmap, honestly not yet fine-tuned.
