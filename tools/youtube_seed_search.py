"""One-off wide YouTube search for new channels (keyless; scrapes the search results page).
Usage: python3 youtube_seed_search.py search.json
Edit QUERIES and NAMED to match profile.md. Then run youtube_seed_vet.py on the output.
"""
import json, re, subprocess, sys, time
from urllib.parse import quote_plus

OUT = sys.argv[1]
QUERIES = [
    "AI agents production architecture talk", "building AI agents lessons learned production",
    "Amazon Bedrock AgentCore", "Bedrock agents deep dive re:Invent", "AWS re:Invent agentic AI session",
    "Strands agents SDK", "MCP server production", "Model Context Protocol deep dive",
    "A2A agent to agent protocol", "agent evals", "LLM evaluation in production",
    "context engineering AI agents", "agent memory architecture", "multi-agent systems engineering",
    "prompt injection agent security", "AI agent security threat model", "agent identity authorization OAuth",
    "coding agents engineering team adoption", "Claude Code workflow", "AI code review agents",
    "agentic engineering talk", "AI platform engineering", "LLM observability tracing OpenTelemetry",
    "durable execution agents workflow", "agents data warehouse text to SQL", "RAG at scale production",
    "AI agents Databricks Snowflake data platform", "distributed systems architecture talk 2026",
    "software architecture AI era", "engineering leadership AI adoption",
]

def get(url):
    return subprocess.run(['curl', '-sL', '--compressed', '-m', '25', '-A', 'Mozilla/5.0',
                           '-H', 'Accept-Language: en-US', url], capture_output=True, text=True).stdout

def initial_data(html):
    m = re.search(r'var ytInitialData = (\{.*?\});</script>', html)
    return json.loads(m.group(1)) if m else None

def walk(o, key, out):
    if isinstance(o, dict):
        if key in o:
            out.append(o[key])
        for v in o.values():
            walk(v, key, out)
    elif isinstance(o, list):
        for v in o:
            walk(v, key, out)

def secs(t):
    n = 0
    for p in (t or '0').split(':'):
        n = n * 60 + int(p)
    return n

def months_ago(t):
    t = (t or '').replace('Streamed ', '')
    m = re.match(r'(\d+)\s*(seconds?|minutes?|min|hours?|h|days?|d|weeks?|w|months?|mo|years?|y)\b', t)
    if not m:
        return None
    n, u = int(m.group(1)), m.group(2)
    if u.startswith('mo'): return n
    if u.startswith('y'): return n * 12
    if u.startswith('w'): return n / 4.3
    if u.startswith('d'): return n / 30
    return 0

def views(t):
    m = re.match(r'([\d,]+)', (t or '').replace('No views', '0'))
    return int(m.group(1).replace(',', '')) if m else 0

videos, channels, failures = [], {}, []
for q in QUERIES:
    d = initial_data(get('https://www.youtube.com/results?search_query=' + quote_plus(q)))
    if not d:
        failures.append(q); continue
    vrs = []; walk(d, 'videoRenderer', vrs)
    for v in vrs:
        try:
            run = v['ownerText']['runs'][0]
            cid = run['navigationEndpoint']['browseEndpoint']['browseId']
        except (KeyError, IndexError):
            continue
        rec = dict(query=q, id=v.get('videoId'), title=''.join(r['text'] for r in v['title']['runs']),
                   channel=run['text'], channel_id=cid, length_s=secs(v.get('lengthText', {}).get('simpleText')),
                   views=views(v.get('viewCountText', {}).get('simpleText')),
                   months=months_ago(v.get('publishedTimeText', {}).get('simpleText')))
        rec['qualifies'] = rec['length_s'] >= 15 * 60 and rec['months'] is not None and rec['months'] <= 12
        videos.append(rec)
        c = channels.setdefault(cid, dict(name=run['text'], id=cid, queries=set(), qualifying=[], all_hits=0))
        c['all_hits'] += 1
        if rec['qualifies']:
            c['queries'].add(q); c['qualifying'].append(rec)
    time.sleep(1.5)

# Named conference / community channels, found through channel search
NAMED = ["AWS Events", "AWS Developers", "InfoQ", "CNCF", "Databricks", "Snowflake Developers", "MLOps Community",
         "PyData", "Hugging Face", "LangChain", "Microsoft Developer", "Google for Developers", "GOTO Conferences",
         "NDC Conferences", "Strange Loop", "Stanford Online", "Weights & Biases", "Pragmatic Engineer",
         "Anyscale", "Temporal", "Hamel Husain", "Simon Willison", "IBM Technology", "Two Minute Papers", "Yannic Kilcher"]
named = {}
for n in NAMED:
    d = initial_data(get('https://www.youtube.com/results?sp=EgIQAg%253D%253D&search_query=' + quote_plus(n)))
    crs = []; walk(d or {}, 'channelRenderer', crs)
    if crs:
        c = crs[0]
        named[n] = dict(name=c['title']['simpleText'], id=c['channelId'])
    else:
        named[n] = None
    time.sleep(1.5)

for c in channels.values():
    c['queries'] = sorted(c['queries'])
json.dump(dict(videos=videos, channels=channels, named=named, failures=failures), open(OUT, 'w'), indent=1)
ranked = sorted(channels.values(), key=lambda c: (len(c['queries']), len(c['qualifying'])), reverse=True)
print(f'searches: {len(QUERIES)} (failed {len(failures)}), videos: {len(videos)}, qualifying: {sum(v["qualifies"] for v in videos)}, channels: {len(channels)}')
for c in ranked[:45]:
    print(f"{len(c['queries']):2} topics | {len(c['qualifying']):2} vids | {c['name'][:32]:32} | {c['id']}")
print('named:'); [print(' ', k, v) for k, v in named.items()]
