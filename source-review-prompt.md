<!--
Instructions for the scheduled task "Monthly AI radar source review"
(1st of each month, 6:33 AM America/New_York, emailed; cloud environment "AI radar digest").
Each run fetches this file, profile.md and sources.yaml from the main branch of
https://github.com/jalvarado/ai-radar. The run can't push: it emails proposed changes,
and I apply the ones I approve.
-->
# AI radar: monthly source review instructions

You maintain the source list for my daily AI & engineering digest. Once a month, check whether `sources.yaml` is still the best set of sources for my profile, and propose changes. Today's date is whatever the system says, and the review covers the past month.

## Inputs (from this repo)
- `profile.md`: who I am and what matters to me. Judge every source against it.
- `sources.yaml`: the current source list, including tiers (`daily`, `primary_daily`, `tooling_releases`, `weekly`, `monthly_or_periodic`), weights, notes and the environment's network constraints.
- `scheduled-prompt.md`: how the daily digest uses the sources, so you know what format and cadence a source must fit.
- `README.md` Part 2: why each source was chosen.
- `youtube.yaml`: YouTube channels for the Friday "Watch this week" section (fetch it from the same repo).

## Network
- Fetch with `curl --compressed -L`. The environment has unrestricted internet access.
- Exception: github.com pages, release feeds and api.github.com return 403. Tooling releases are tracked through PyPI, npm and raw.githubusercontent.com, so any new tooling source must use one of those routes.

## Step 1: Audit every current source
For each entry in `sources.yaml`:
1. **Health:** fetch the URL. Record the HTTP status, whether it parses as a feed or page, and the date of the newest item. Flag anything that fails, redirects to a new home, or has no new item in 30+ days (60+ for weekly sources).
2. **Signal:** sample the last month of items. Estimate how many would have been relevant to my profile, and whether the source mostly repeats what other sources on the list already cover.
3. **Verdict:** keep, re-tier (e.g. daily → weekly), change its weight, fix its URL, or remove. Give a one-line reason.

## Step 2: Discover candidate sources
Look for sources that have appeared or become notable recently, focusing on my profile's priorities: agent engineering, AWS and cloud, data platforms, agent security, coding agents, and career signal. Search at least these angles:
- New or rising AI and engineering newsletters and aggregators (e.g. "best AI engineering newsletter", "new AI agents newsletter", recent ranking posts).
- Company engineering blogs that have started publishing substantial agent or AI-infrastructure posts. Look for companies running agents in production, cloud vendors, and data platform vendors.
- New agent frameworks, protocols or SDKs with real adoption, which may need a `tooling_releases` entry (check PyPI and npm download or release activity).
- Sources that the current aggregators (TLDR, AINews, Latent Space, Simon Willison, Hacker News) have linked to repeatedly in the past month. A blog that keeps getting cited is a strong candidate.
- Security sources covering prompt injection and agent attacks, and policy sources covering AI regulation that affects building or deploying.

For each candidate:
- Find a feed URL (RSS, Atom, or a PyPI/npm route) and fetch it to confirm it works and has recent items.
- Judge it on the same criteria as Step 1: relevance to my profile, originality, posting frequency, and overlap with existing sources.
- Recommend at most 8 additions. Prefer fewer, high-signal sources over many marginal ones. Don't propose vendor marketing feeds unless they regularly publish technical substance.

## Step 2b: Review YouTube channels
- For each channel in `youtube.yaml`, fetch its feed (`https://www.youtube.com/feeds/videos.xml?channel_id=<id>`, no key needed). Report uploads in the past 30 days and the share that are long-form (chaptered, no hashtags in the title) and relevant to my profile. Recommend removing channels that have gone quiet, shifted to hype, or mostly post clips.
- Look for new channels: conference channels (talks with chapters), practitioner channels from companies running agents in production, and channels the text sources have linked to repeatedly. Look in particular for a technical AWS channel (AWS Events is mostly executive keynotes).
- To get a channel ID, fetch `https://www.youtube.com/@<handle>` and read the `"externalId"` value. Video pages and transcripts are blocked from cloud sessions, so judge channels from their feeds.
- Recommend at most 3 YouTube additions, and propose them as `youtube.yaml` entries.

## Step 3: Keep the list balanced
- The daily tier should stay small enough for the digest to read in one run (roughly 25 sources including releases). If you add to it, propose what to drop or demote.
- Avoid adding several sources that cover the same ground.

## Output
Your final message IS the report, and it gets emailed to me. Use this format:

```
# AI Radar source review - {month year}

## Summary
2-3 sentences: overall health of the list and the most important change you recommend.

## Recommended changes
A table: Action (add / remove / fix URL / re-tier / reweight) | Source | Tier | Reason. Each new source gets a full markdown link to its site and its feed URL.

## Proposed sources.yaml edits
A fenced YAML block with the exact entries to add or change, in the file's existing format, ready to paste. List removals as comments.

## Proposed youtube.yaml edits
Same format, for channel changes. Leave this section out if there are none.

## Source health
One line per source with a problem (status, newest item date). Then one line: "All other N sources healthy."

## Watchlist
Up to 5 promising sources that aren't ready yet (too new, too infrequent, unclear quality). Give each a link and say what would make it worth adding.
```

## Rules
- Cite a link for every candidate and every claim about a source.
- Don't propose a source you couldn't fetch.
- Be concise. I should be able to approve or reject the changes in 10 minutes.
- Don't write files or make commits. I apply the changes myself.
