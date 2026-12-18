"""Vets channels found by youtube_seed_search.py using their public feeds (last 15 videos).
Usage: python3 youtube_seed_vet.py search.json vet.json
Measures uploads/month, clip share, chaptered share, hype share, relevant-title share, median views and like rate.
EXISTING lists channel IDs already in youtube.yaml, which are skipped.
"""
import json, re, statistics, subprocess, sys, time, datetime as dt
import xml.etree.ElementTree as ET

S = json.load(open(sys.argv[1]))
NS = {'a': 'http://www.w3.org/2005/Atom', 'yt': 'http://www.youtube.com/xml/schemas/2015', 'm': 'http://search.yahoo.com/mrss/'}
NOW = dt.datetime.now(dt.timezone.utc)
HYPE = re.compile(r"\b(insane|crazy|changes everything|is dead|game[- ]?changer|shocking|mind[- ]?blowing|you won.t believe|destroys|secret|must[- ]see|wtf|omg|easiest|in \d+ minutes|without code|no[- ]code|make money|\$\d+k)\b", re.I)
REL = re.compile(r"\b(agents?|agentic|mcp|llms?|evals?|evaluation|rag|context|architect\w*|platform|security|bedrock|agentcore|aws|data|production|engineer\w*|kubernetes|distributed|observability|coding|claude|codex|inference|workflow|system design|scal\w+|infra\w*|devops|software)\b", re.I)
CHAP = re.compile(r"(?m)^\s*\(?(?:\d{1,2}:)?\d{1,2}:\d{2}\)?\s*[-–—:]?\s*\S")
EXISTING = {'UCLKPca3kwwd-B59HNr-_lvA', 'UCxBcwypKK-W3GHd_RZ9FZrQ', 'UCJS9pqu9BzkAMNTmzNMNhvg', 'UCkQX1tChV7Z7l1LFF4L9j_g', 'UCXl4i9dYBrFOabk0xGmbkRA'}

def get(u):
    return subprocess.run(['curl', '-sL', '--compressed', '-m', '25', '-A', 'Mozilla/5.0', u], capture_output=True, text=True).stdout

cands = {}
for c in S['channels'].values():
    if len(c['queries']) >= 2:
        cands[c['id']] = dict(name=c['name'], topics=len(c['queries']), search_vids=len(c['qualifying']),
                              best=sorted(c['qualifying'], key=lambda v: v['views'], reverse=True)[:3])
for n, c in S['named'].items():
    if c and c['id'] not in cands:
        sc = S['channels'].get(c['id'])
        cands[c['id']] = dict(name=c['name'], topics=len(sc['queries']) if sc else 0, search_vids=len(sc['qualifying']) if sc else 0,
                              best=sorted(sc['qualifying'], key=lambda v: v['views'], reverse=True)[:3] if sc else [])
for cid in EXISTING:
    cands.pop(cid, None)

rows = []
for cid, c in cands.items():
    try:
        root = ET.fromstring(get(f'https://www.youtube.com/feeds/videos.xml?channel_id={cid}'))
    except ET.ParseError:
        rows.append(dict(id=cid, **c, error='feed failed')); continue
    es = root.findall('a:entry', NS)
    vids = []
    for e in es:
        g = e.find('m:group', NS); st = g.find('m:community/m:statistics', NS); rt = g.find('m:community/m:starRating', NS)
        title = e.findtext('a:title', '', NS); desc = g.findtext('m:description', '', NS) or ''
        pub = dt.datetime.fromisoformat(e.findtext('a:published', '', NS))
        views = int(st.get('views')) if st is not None else 0; likes = int(rt.get('count')) if rt is not None else 0
        vids.append(dict(title=title, pub=pub, views=views, likes=likes,
                         clip='#shorts' in (title + desc).lower() or bool(re.search(r'#\w+', title)),
                         chaptered=len(CHAP.findall(desc)) >= 3, hype=bool(HYPE.search(title)), rel=bool(REL.search(title)),
                         age=(NOW - pub).days))
    if not vids:
        rows.append(dict(id=cid, **c, error='empty feed')); continue
    span_days = max((NOW - min(v['pub'] for v in vids)).days, 1)
    full = [v for v in vids if not v['clip']]
    lr = [v['likes'] / v['views'] for v in full if v['views'] > 100 and v['age'] >= 3]
    rows.append(dict(id=cid, **c,
        uploads_per_month=round(len(vids) / span_days * 30, 1), last_upload_days=min(v['age'] for v in vids),
        clip_share=round(1 - len(full) / len(vids), 2),
        chaptered_share=round(sum(v['chaptered'] for v in full) / len(full), 2) if full else 0,
        hype_share=round(sum(v['hype'] for v in vids) / len(vids), 2),
        relevant_share=round(sum(v['rel'] for v in full) / len(full), 2) if full else 0,
        median_views=int(statistics.median([v['views'] for v in full])) if full else 0,
        median_like_rate=round(statistics.median(lr), 4) if lr else None,
        recent_titles=[v['title'][:80] for v in vids[:6]]))
    time.sleep(0.5)

json.dump(rows, open(sys.argv[2], 'w'), indent=1, default=str)
rows = [r for r in rows if 'error' not in r]
print(f'vetted {len(rows)} channels')
for r in sorted(rows, key=lambda r: (r['relevant_share'] - r['hype_share'] - r['clip_share'] + r['chaptered_share'] * 0.5 + r['topics'] * 0.05), reverse=True):
    print(f"{r['name'][:28]:28} topics={r['topics']:2} up/mo={r['uploads_per_month']:5} last={r['last_upload_days']:3}d clip={r['clip_share']:.2f} chap={r['chaptered_share']:.2f} hype={r['hype_share']:.2f} rel={r['relevant_share']:.2f} medV={r['median_views']:7} like={r['median_like_rate']}")
