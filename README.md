# AI Agents & Engineering Radar: Research Brief and Source List

*Compiled 2026-12-18. Feed URLs were checked in a test run of the scheduled digest on 2026-12-18. `sources.yaml` holds the current, verified list.*

This folder contains:

| File | Purpose |
|---|---|
| `README.md` | This brief: the state of AI agents, best practices, and a curated source list with reasons for each pick |
| `sources.yaml` | Machine-readable source list (tiers, cadence, feed URLs, topic tags) for a scheduled agent to read |
| `digest-prompt.md` | The original, generic digest prompt (assumes saved state between runs) |
| `scheduled-prompt.md` | Instructions the weekday scheduled task fetches and follows on every run |
| `source-review-prompt.md` | Instructions for the monthly scheduled source review, which audits `sources.yaml` and proposes new sources |
| `scheduled-tasks.md` | Both scheduled tasks: schedules, environment, task IDs, and the short prompts stored in each task |
| `youtube.yaml` | YouTube channels and scoring settings for the Friday "Watch this week" section |
| `tools/youtube_scan.py` | Keyless scan that scores recent videos from those channels and from YouTube links in the text sources |
| `tools/youtube_seed_search.py`, `tools/youtube_seed_vet.py` | One-off wide YouTube search for new channels, and channel vetting |
| `research/` | One-off research reports, such as the initial YouTube search |
| `profile.md` | Your profile; the digest ranks items against it |

---

## Part 1: Where AI agents are right now (late 2026)

### 1.1 Big developments to know

1. **Protocols are consolidating.** MCP (Model Context Protocol) is now the default way to connect agents to tools and data, and it's governed through the Linux Foundation's Agentic AI Foundation rather than one vendor. Google's A2A (agent-to-agent) and **A2UI 1.0** (agents returning interactive UIs, released Dec 2026) round out the stack. **Agent Skills** (packaged instructions plus scripts loaded on demand) have become a common way to give agents procedural know-how. *Career implication:* "can you expose our systems over MCP, securely" is now a routine architecture question.
2. **Computer-use and browser agents are shipping.** OpenAI and Google both shipped screen-operating agents in mid-December 2026. OpenAI reports that leading enterprises are about 7x more likely to use agents regularly for browser and computer tasks. Expect "agent-friendly" UIs and APIs to become a design concern.
3. **Coding agents changed how software gets built.** Claude Code, Codex, Cursor, Copilot agent mode and similar tools run long autonomous tasks, parallel sessions, and cloud background agents. The term for the discipline is now **agentic engineering**. The bottleneck has moved from writing code to specifying work, reviewing it, and verifying it.
4. **Agents are becoming a workforce, and they need identity.** Reports have Anthropic running tens of thousands of internal agents that form their own teams. Vendors are shipping **agent identity and governance** products (e.g. Microsoft's identity management for agents in M365, Akamai's agent security tooling), and agent-security startups are being acquired. Agent IAM, audit, and policy are an emerging specialty.
5. **Regulation is getting concrete.** The EU AI Act obligations are phasing in, with debate over delays. The EU's proposed Quality Jobs Act would bar algorithms from making dismissal decisions. The UK CMA ordered Meta to keep WhatsApp open to rival agents. Agent interoperability is becoming a competition-law issue.

### 1.2 Best practices with broad consensus

These come from vendor engineering blogs (Anthropic, OpenAI, Google), practitioners (Simon Willison, Latent Space), and production write-ups.

**Architecture**
- **Start with the simplest thing that works.** Use a deterministic workflow, then a single agent with tools, and go multi-agent only once you've measured the need. Multi-agent systems spend far more tokens. They pay off for broad, parallelizable work like research and hurt for tightly coupled work.
- **Keep the model out of deterministic work.** Math, lookups, and DB queries belong in typed, tested tools. The LLM decides; code executes.
- **Use explicit state plus checkpoints for long runs.** Make steps idempotent so retries don't duplicate side effects, and resume from the last checkpoint instead of restarting.
- **Put a human approval gate on irreversible actions** (payments, deletes, external sends, prod deploys).

**Context engineering** (which has replaced "prompt engineering" as the core skill)
- Treat the context window as a finite attention budget: *the smallest set of high-signal tokens*. Quality degrades as context grows ("context rot").
- Persist big tool outputs to files or external memory and pass references, not blobs.
- Isolate sub-tasks in sub-agents with fresh contexts ("context quarantine"), and compact or summarize long histories.
- Keep system prompts focused. Load long procedures on demand through skills or tool docs.

**Tools**
- Design tools for agents, not humans: few, well-named, well-documented tools with token-efficient outputs and helpful error messages. Tool descriptions are prompts.

**Security**
- Treat tool access as an IAM problem: least privilege, scoped credentials, sandboxed execution, network allowlists.
- Prompt injection is still unsolved. Avoid the **"lethal trifecta"** (Willison): private data access + untrusted content + an exfiltration channel in one agent. Break at least one leg.

**Quality and operations**
- **Evals are the unit tests of agent systems.** Build task-level evals early and run them on every prompt, model, or tool change. Grade the outcome, not just the trajectory.
- Trace everything (OpenTelemetry GenAI semantic conventions are the emerging standard), and monitor cost, latency, failure modes, and drift.
- Pin model versions and re-run evals before upgrading.

**Working with coding agents (personal productivity)**
- Write specs and plans first, give agents a way to verify their own work (tests, linters, running the app), keep instructions in repo files (`CLAUDE.md`/`AGENTS.md`), run agents in parallel on isolated worktrees, and review diffs like a senior reviewer.

---

## Part 2: Sources to monitor

Sources are tiered by **signal per minute**. Tier 1 goes into the daily scan. Tier 2 is weekly. Tier 3 covers primary sources: the digest agent should follow links into these, and scan their feeds weekly.

### Tier 1: Daily aggregators (the "TLDR layer")

| Source | Why | Access |
|---|---|---|
| **TLDR AI** | Densest daily scan, about 20 links of launches, research, and engineering | `https://tldr.tech/api/rss/ai` |
| **TLDR (Tech), TLDR Dev, TLDR DevOps, TLDR InfoSec** | Same format for broader engineering, devops, and security | `https://tldr.tech/api/rss/dev`, `/devops`, `/infosec` |
| **AINews (smol.ai)** | Very comprehensive. It summarizes AI Discords, Reddit, and X daily, so it catches things before newsletters do | `https://latent.space/feed` (posts titled `[AINews]`) |
| **Simon Willison's Weblog** | The single best practitioner voice on LLMs, agents, and security. Short, frequent, honest | `https://simonwillison.net/atom/everything/` |
| **Hacker News (AI-filtered)** | Community reaction and what engineers argue about | `https://hnrss.org/newest?q=agent+OR+LLM+OR+MCP+OR+Claude+OR+OpenAI&points=100` (Algolia HN API as fallback) |

### Tier 2: Weekly deep dives and synthesis

| Source | Focus |
|---|---|
| **Latent Space** (newsletter + podcast) | AI engineering: evals, inference, agent architectures. *The* AI engineer publication |
| **The Batch** (DeepLearning.AI) | Weekly synthesis from Andrew Ng's team |
| **Import AI** (Jack Clark) | Research and policy, with a forward-looking angle |
| **Ahead of AI** (Sebastian Raschka) | Model architectures and training, explained clearly |
| **Interconnects** (Nathan Lambert) | Open models, post-training, RL, industry analysis |
| **AlphaSignal** | Papers, repos, and model releases ranked for signal |
| **The Pragmatic Engineer** (Gergely Orosz) | How AI is changing engineering orgs, hiring, and careers. Best source for **career** signal (paid) |
| **ByteByteGo** | System design and architecture, visual explainers |
| **InfoQ** (architecture + AI/ML feeds) | Enterprise architecture, conference talks, adoption reports |
| **Cloudflare Blog** | Agent infrastructure and security write-ups from Cloudflare's own production systems |
| **AWS Architecture Blog** | "How we built it" architecture posts on AWS, including AgentCore |
| **Hugging Face Daily Papers** | Weekly skim of the most-discussed research papers |
| **Martin Fowler's site** | Slow but authoritative. Has a running series on GenAI and software delivery |
| **Software Lead Weekly / LeadDev** | Engineering leadership and org changes |
| **Thoughtworks Technology Radar** (twice a year) | Adopt/Trial/Assess/Hold calls on tools and techniques |

### Tier 3: Primary sources (where news actually originates)

- **Lab engineering blogs and changelogs:** Anthropic (News + **Engineering** blog), OpenAI (News + Developers blog + cookbook), Google DeepMind / Google Developers AI, Meta AI, Mistral, Microsoft AI / Azure AI Foundry, AWS ML blog / Bedrock AgentCore. (Mistral is checked weekly; TLDR AI covers its big launches the same day.)
- **Agent tooling releases:** GitHub release feeds are blocked in scheduled cloud sessions, so track releases through package registries. PyPI: `https://pypi.org/rss/project/<name>/releases.xml` for `langgraph`, `google-adk`, `pydantic-ai`, `openai-agents`, `a2a-sdk`, `mcp`, `strands-agents`, `claude-agent-sdk`, `bedrock-agentcore`. npm: `https://registry.npmjs.org/<pkg>` for `@anthropic-ai/claude-code`, `@openai/codex`, `@modelcontextprotocol/sdk`. Read changelogs from `raw.githubusercontent.com/<org>/<repo>/main/CHANGELOG.md`. The GitHub Changelog is at `https://github.blog/changelog/feed/`.
- **Research:** arXiv cs.AI / cs.CL / cs.SE (filtered through **Hugging Face Daily Papers**, `https://huggingface.co/papers`), plus METR, Epoch AI, and Stanford HAI for capability and trend measurement.
- **Benchmarks and leaderboards:** LMArena, SWE-bench, Terminal-Bench, Artificial Analysis, METR time-horizon reports.
- **Security:** OWASP Top 10 for LLM / Agentic AI, Embrace The Red (Johann Rehberger), Simon Willison's `prompt-injection` tag.
- **Policy:** EU AI Act Office updates, NIST AI (AI RMF, CAISI), UK AISI.
- **Conferences (talks published on YouTube):** AI Engineer World's Fair / AI Engineer Summit, QCon / InfoQ, NeurIPS (for research trends).

### Tier 4: Career and market signal (weekly or monthly)

- **The Pragmatic Engineer**: job market, layoffs, AI's effect on roles.
- **Stack Overflow Developer Survey** (annual), **State of AI Report** (annual, Oct), **Stanford AI Index** (annual, Apr), and **Menlo Ventures / a16z** enterprise AI reports, for adoption trends.
- **Hacker News "Who's Hiring"** (monthly): which skills are in demand. An agent can diff keyword frequency month over month.

### Podcasts and video
The Friday digest includes a **"Watch this week"** section of at most 5 videos. `tools/youtube_scan.py` reads the channel feeds in `youtube.yaml` (no API key needed) and scores recent videos on:
- like rate (technical talks typically get about 1%)
- views compared with the channel's usual numbers
- chapter count
- links to code, papers or slides
- hype words in the title
- links from your text sources, excluding a source linking its own videos

It skips Shorts and hashtag clips. The agent then picks videos by relevance to your profile; the score is only a pre-filter. Video pages and transcripts are blocked from cloud sessions, so judgments come from titles, descriptions and chapters. The monthly source review maintains the channel list.

---

## Part 3: How to automate this

**Recommended cadence**
- **Daily (weekday mornings, about 5 min to read):** Tier 1 + Tier 3 release feeds, deduplicated. Output: top 5 to 10 items ranked by priority.
- **Weekly (Fridays, about 20 min):** Tier 2 + Tier 4 + a "themes of the week" synthesis, plus 1 to 3 recommended deep dives.
- **Monthly:** a "what changed in best practices" diff and a skills-demand check.

**Design notes for the agent**
1. **Pull from feeds, not search, when possible.** It's deterministic, cheap, and you can deduplicate by URL. Use web search only to fill gaps and to verify claims.
2. **Deduplicate across sources.** The same launch appears in 5 newsletters. Cluster by story and record how many sources covered it, since coverage count is a good importance signal.
3. **Keep state.** Store seen URLs and a running "themes" file so the agent can say "this is the third week MCP security has come up."
4. **Rank against your profile.** Give the agent a short `profile.md` (role, stack, goals, things you don't care about). Relevance to you matters more than global hype.
5. **Always link the primary source.** Instruct the agent to follow aggregator links to the original announcement or paper and cite that.
6. **Network access:** the scheduled task runs in the "AI radar digest" cloud environment, which has unrestricted internet access so the agent can follow aggregator links to original sources. That's acceptable because runs hold no secrets, connectors or push access. Revisit this if you ever give the runs credentials. GitHub pages and APIs stay blocked, so releases come from PyPI and npm.

The scheduled task (weekdays at 6:41 AM ET, emailed) fetches `scheduled-prompt.md`, `profile.md` and `sources.yaml` from the `main` branch of this repo at the start of every run.

A second scheduled task, **Monthly AI radar source review** (the 1st of each month at 6:33 AM ET, emailed), follows `source-review-prompt.md`. It checks every source's health and signal, searches for new aggregators, blogs and tooling worth adding, and emails proposed `sources.yaml` edits. It can't push, so you apply the changes you approve.

**To change the digest, edit those files and push to `main`.** The next run picks up the change. Note that:
- The repo must stay public, because runs read it through `raw.githubusercontent.com` without credentials.

---

### References used for this brief
- Anthropic, *Effective context engineering for AI agents*: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Simon Willison, agentic-engineering and context-engineering tags: https://simonwillison.net/tags/agentic-engineering/ , https://simonwillison.net/tags/context-engineering
- MLflow, *Building production-ready AI agents in 2026*: https://mlflow.org/articles/building-production-ready-ai-agents-in-2026/
- WhoisJSON, *AI Agent Engineering in 2026*: https://blog.whoisjsonapi.com/ai-agent-engineering-in-2026-architectures-patterns-and-real-world-systems/
- Dev Note, *AI Agents in Production: patterns and pitfalls*: https://devstarsj.github.io/ai/2026/05/07/ai-agents-in-production-patterns-pitfalls-2026/
- The Neuron, Dec 16 2026 digest: https://www.theneuron.ai/digest/everything-that-happened-in-ai-today-december-16-2026/
- DEV, *5 AI stories from December 2026*: https://dev.to/xzawed/5-ai-stories-from-december-2026-every-developer-should-know-26om
- AI Agents Directory news briefs: https://aiagentsdirectory.com/news/ai-agents-news-brief-december-7-2026
- daily.dev, *Best newsletters for AI engineers*: https://daily.dev/blog/best-newsletters-ai-engineers/
- DataCamp, *Best AI newsletters*: https://www.datacamp.com/blog/best-ai-newsletters
- The CTO Club, *Best software engineering newsletters*: https://thectoclub.com/career/best-software-engineering-newsletters/
- InfoQ Architects' Newsletter: https://www.infoq.com/architects-newsletter
- FeedSpot architecture RSS list: https://rss.feedspot.com/software_architecture_rss_feeds/
- Feeder tldr.tech feed directory: https://feeder.co/discover/site/tldr.tech
- smol AI News (moved to news.smol.ai): https://buttondown.com/ainews/
- hnrss: https://github.com/kakwa/hnrss
- Alan Turing Institute ai-rss-feeds (feeds for sites without RSS): https://github.com/alan-turing-institute/ai-rss-feeds
