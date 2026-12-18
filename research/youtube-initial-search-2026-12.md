# YouTube initial search: December 2026

A one-off wide search for YouTube channels and videos worth adding to the radar. It ran on 2026-12-18 with no API key, using `tools/youtube_seed_search.py` and `tools/youtube_seed_vet.py`.

**Method**
1. **Search:** 30 YouTube searches built from `profile.md` (agent architecture, AgentCore, MCP, evals, context engineering, agent security, coding agents in teams, data platforms, platform engineering, architecture, leadership), plus 25 conference and community channels looked up by name. That returned 535 videos from 276 channels.
2. **Filter:** kept videos that are 15+ minutes long and less than a year old (340 videos).
3. **Group:** grouped them by channel. A channel that ranks across many topics is a stronger signal than a single viral video.
4. **Vet:** checked the 54 strongest channels against their last 15 uploads. Measured uploads per month, share of Shorts and hashtag clips, share of chaptered videos, hype in titles, share of titles relevant to the profile, median views and like rate.
5. **Judge:** read the titles and top videos and judged fit against the profile.

Videos weren't watched, because transcripts are blocked from cloud sessions. Judgments come from titles, speakers, descriptions and metrics.

## Recommended channel additions

| Channel | Why | Topics matched | Uploads/mo | Chaptered | Relevant titles | Hype |
|---|---|---|---|---|---|---|
| [Stanford Online](https://www.youtube.com/@stanfordonline) | Full CS329Z (AI agents) and CME295 (LLMs) lectures on context engineering, memory, multi-agent systems, coding agents and evals. The deepest material found. It also posts many unrelated courses, so the digest must filter by title. | 9 | 26 | 27% | 60% | 0% |
| [AWS Developers](https://www.youtube.com/@awsdevelopers) | The technical AWS channel the review was looking for: AgentCore Runtime, Strands, AWS MCP server and agent skills. Its AgentCore deploy video has 1.1M views. | 2 | 26 | 45% | 64% | 0% |
| [LangChain](https://www.youtube.com/@LangChain) | Agent engineering, evals, traces and context engineering. A vendor channel, but technical and consistent, with no hype. | 4 | 30 | 80% | 87% | 0% |
| [Beyond Coding](https://www.youtube.com/@BeyondCoding) | Long interviews with CTOs and engineering leaders on running teams with coding agents (Picnic, JetBrains, DeepMind). Directly useful for leading adoption. | 3 | 11 | 40% | 80% | 0% |
| [The Pragmatic Engineer](https://www.youtube.com/@pragmaticengineer) | Video interviews such as Martin Fowler, Grady Booch, Martin Kleppmann and Angie Jones. Your best career-signal source. The newsletter is already in `sources.yaml`, so the newsletter feed is set as `self_feed`. | 2 | 19 | 27% | 40% | 0% |

### Proposed `youtube.yaml` entries
```yaml
  - {name: Stanford Online,        handle: stanfordonline,      id: UCBa5G_ESCn8Yd4vw5U-gIcg, weight: 2, tags: [courses, agents, llms], note: "only agent/LLM course lectures (CS329Z, CME295 and similar); skip other courses"}
  - {name: AWS Developers,         handle: awsdevelopers,       id: UCT-nPlVzJI-ccQXlxjSvJmw, weight: 2, tags: [aws, agentcore, how-to]}
  - {name: LangChain,              handle: LangChain,           id: UCC-lyoTfSrcJzA1ab3APAgw, weight: 2, tags: [agent-engineering, evals], note: "vendor channel; prefer concept and case-study videos over product demos"}
  - {name: Beyond Coding,          handle: BeyondCoding,        id: UCdMz6KKEDW_1Qqas-ya7S6w, weight: 2, tags: [coding-agents, leadership, interviews]}
  - {name: The Pragmatic Engineer, handle: pragmaticengineer,   id: UCPbwhExawYrn9xxI21TFfyw, weight: 2, tags: [career, eng-orgs, interviews], self_feed: "https://newsletter.pragmaticengineer.com/feed"}
```

## One-time watch list (best of the past year)

The weekly section only covers new uploads. These are older videos worth watching once, roughly in priority order for your profile.

**Agents on AWS**
1. [Deploy Production-Ready Agents in 22 Minutes with AgentCore Runtime](https://www.youtube.com/watch?v=Q-tYIAuv9WI) (AWS Developers, 22 min)
2. [Building your first production-ready AI agent with Amazon Bedrock AgentCore](https://www.youtube.com/watch?v=wzIQDPFQx30) (AWS Events, 60 min)
3. [AWS re:Invent 2026: Data & AI Keynote](https://www.youtube.com/watch?v=z8R2Bu9C7y8) (Amazon Web Services, 99 min). This year's AWS data and agent announcements; skim the chapters.

**Agent architecture and engineering**

4. [How We Build Effective Agents](https://www.youtube.com/watch?v=D7_ipDqhtwk) by Barry Zhang, Anthropic (AI Engineer, 15 min)
5. [The Multi-Agent Architecture That Actually Ships](https://www.youtube.com/watch?v=ow1we5PzK-o) by Luke Alvoeiro, Factory (AI Engineer, 18 min)
6. [LLMs for Agent Builders: Context Engineering](https://www.youtube.com/watch?v=Vr1NzH8bT44) (Stanford CS329Z Lecture 2, 77 min)
7. [How AI Agent Memory Works](https://www.youtube.com/watch?v=qh5tP6PBZ6U) (Stanford CS329Z Lecture 7, 78 min)
8. [Multi-Agent Systems: When More Agents Help or Hurt](https://www.youtube.com/watch?v=TlX_ft_PQIM) (Stanford CS329Z Lecture 8, 78 min)
9. [Building Agents with Model Context Protocol: Full Workshop](https://www.youtube.com/watch?v=kQmXtrmQ5Zg) by Mahesh Murag, Anthropic (AI Engineer, 104 min)
10. [OpenAI + Temporal: Building Durable, Production Ready Agents](https://www.youtube.com/watch?v=k8cnVCMYmNc) by Cornelia Davis (AI Engineer, 78 min)

**Coding agents and leading adoption**

11. [How Anthropic uses Claude Code: Agentic Software Engineering at Scale](https://www.youtube.com/watch?v=shZgedW15vg) by Daisy Hollman (NDC, 60 min)
12. [The Death of the Code Review: What the Data Actually Says](https://www.youtube.com/watch?v=_mi3alkqy4s) by Laurie Voss, Arize (AI Engineer, 24 min)
13. [Coding is no longer the constraint: Scaling devex to teams and agents at Spotify](https://www.youtube.com/watch?v=zFslvuvYifQ) (Claude, 27 min)
14. [Picnic CTO's Rules for Engineering With Coding Agents](https://www.youtube.com/watch?v=qUNCUpouHV8) (Beyond Coding, 62 min)
15. [How Coding Agents Work: SWE-agent & Claude Code](https://www.youtube.com/watch?v=kx6314HoVPI) (Stanford CS329Z Lecture 15, 82 min)

**Security and career**

16. [OWASP's Top 10 Ways to Attack LLMs](https://www.youtube.com/watch?v=gUNXZMcd2jU) (IBM Technology, 25 min)
17. [How AI will change software engineering, with Martin Fowler](https://www.youtube.com/watch?v=CQmI4XKTa0U) (The Pragmatic Engineer, 108 min)

## Watchlist (not ready yet)

| Channel | Why not yet | What would change that |
|---|---|---|
| [Hamel Husain](https://www.youtube.com/@hamelhusain7140) | Evals-focused and on-topic, but none of his videos passed the 15-minute filter. | Long-form evals content, which is worth checking manually. |
| [Applied with AI (Sanjay Kumar)](https://www.youtube.com/@appliedwithai) | Clear agent-architecture explainers with good metrics, but a solo creator and explainer-level. | A few more videos that go beyond explainers. |
| [Temporal](https://www.youtube.com/@Temporalio) | Durable execution for agents, which matches the profile, but a low-volume vendor channel. | If durable execution becomes a team decision. |
| [NDC Conferences](https://www.youtube.com/@NDC) | Strong one-off talks (Claude Code at Anthropic), but only 7% of recent titles are relevant. | A dedicated AI track channel or playlist feed. |
| [Claude](https://www.youtube.com/@claude) | Good customer engineering talks (Spotify, the Claude Code team), but 56 uploads a month, mostly product clips. | A playlist feed limited to engineering talks. |

## Considered and not recommended

| Channel | Why not |
|---|---|
| Amazon Web Services (main) | About 225 uploads a month of ads, retail stories and support clips. Its keynotes appear in the one-time list instead. |
| AWS Events | Executive and keynote heavy, with no chapters. |
| Dave Ebbelaar | Strong evals and AI-engineering courses a year ago; recent uploads have shifted to freelancing advice. |
| Cole Medin | Relevant topics but hype titles ("...Are Insane") and about 20 uploads a month. |
| Krish Naik | Broad tutorial and career-hype content ("The Hottest AI Career"). |
| IBM Technology | Clear but introductory explainers; only 27% of titles match the profile. |
| Microsoft Developer, Databricks, Snowflake Developers | Product-heavy and outside your AWS focus; only 14% of Snowflake's titles are relevant. |
| CNCF, GOTO, PyData | High-volume general conference uploads with a low share of profile-relevant titles. |
| Hugging Face, Yannic Kilcher, Two Minute Papers | Research-oriented, which your profile treats as neutral. |
| Strange Loop | No uploads in about 3 years (the conference ended). |
| Simon Willison | His blog is already in the digest; his videos are Datasette demos. |

## To repeat this search
Edit `QUERIES` and `NAMED` in `tools/youtube_seed_search.py`, then run:

```
python3 tools/youtube_seed_search.py search.json
python3 tools/youtube_seed_vet.py search.json vet.json
```

The search page isn't an official API and may change. If it stops working, a free YouTube Data API key is the fallback.
