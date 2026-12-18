# Scheduled tasks

Both tasks run as Claude Code cloud scheduled tasks in the personal cloud environment **"AI radar digest"**.
That environment has unrestricted network access, no saved credentials, no connectors, and no push access to this repo.
Each run starts a fresh session and emails its final message to you.

The prompts stored in the tasks are short on purpose: they only load the instruction files from this repo.
To change what a task does, edit the instruction file and push to `main`.
Change the prompts below only if a file is renamed or moved, and keep this file in sync when you do.

| Task | Schedule | Instructions | Task ID |
|---|---|---|---|
| Daily AI radar digest | Weekdays 6:41 AM America/New_York | `scheduled-prompt.md` | `trig_01BuABcUizbQq8iux8FB7NTF` |
| Monthly AI radar source review | 1st of each month, 6:33 AM America/New_York | `source-review-prompt.md` | `trig_011iTN7o5hRJiF5sBKCBHJGL` |

## Testing
Start a test run without any extra text. Extra text arrives as a second message, and the agent then writes the report twice.

## Stored prompt: Daily AI radar digest

```
You are my daily AI & engineering radar. Your instructions, my profile and the source list live in my public GitHub repo jalvarado/ai-radar (branch main).

1. Fetch these files with curl from raw.githubusercontent.com. The github.com website and API are not reachable, so use raw URLs only.
   - https://raw.githubusercontent.com/jalvarado/ai-radar/main/scheduled-prompt.md (the instructions)
   - https://raw.githubusercontent.com/jalvarado/ai-radar/main/profile.md
   - https://raw.githubusercontent.com/jalvarado/ai-radar/main/sources.yaml
   - https://raw.githubusercontent.com/jalvarado/ai-radar/main/README.md (read Part 1.2, best practices)
2. Follow scheduled-prompt.md exactly. Treat the profile and sources as my configuration.
3. Your final message is the report that gets emailed to me.

If any of the first three files can't be fetched after one retry, still produce a best-effort digest of AI-agent and engineering news from the last 24 hours using WebSearch. Start that report with a one-line warning naming the file that failed.
```

## Stored prompt: Monthly AI radar source review

```
You maintain the source list for my AI & engineering digest. Your instructions, my profile and the source list live in my public GitHub repo jalvarado/ai-radar (branch main).

1. Fetch these files with curl from raw.githubusercontent.com. The github.com website and API are not reachable, so use raw URLs only.
   - https://raw.githubusercontent.com/jalvarado/ai-radar/main/source-review-prompt.md (the instructions)
   - https://raw.githubusercontent.com/jalvarado/ai-radar/main/profile.md
   - https://raw.githubusercontent.com/jalvarado/ai-radar/main/sources.yaml
   - https://raw.githubusercontent.com/jalvarado/ai-radar/main/scheduled-prompt.md
   - https://raw.githubusercontent.com/jalvarado/ai-radar/main/README.md (read Part 2)
2. Follow source-review-prompt.md exactly.
3. Your final message is the report that gets emailed to me.

If source-review-prompt.md or sources.yaml can't be fetched after one retry, reply with a short message saying which file failed and stop.
```
