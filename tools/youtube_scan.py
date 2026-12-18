#!/usr/bin/env python3
"""Score recent YouTube videos for the digest's Friday "Watch this week" section.

Usage: python3 youtube_scan.py youtube.yaml sources.yaml > candidates.json

Needs no API key: reads channel feeds, plus YouTube links in the text sources'
recent items. Prints JSON with the top candidates for the agent to judge for
relevance. The scores are a pre-filter; the agent's relevance judgment decides.
"""
import datetime as dt
import json
import re
import statistics
import subprocess
import sys
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from urllib.parse import quote

try:
    import yaml
except ImportError:
    subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', 'pyyaml'], check=True)
    import yaml

NS = {'a': 'http://www.w3.org/2005/Atom', 'yt': 'http://www.youtube.com/xml/schemas/2015',
      'm': 'http://search.yahoo.com/mrss/'}
HYPE = re.compile(r"\b(insane|crazy|changes everything|is dead|game[- ]?changer|shocking|mind[- ]?blowing|"
                  r"you won.t believe|destroys|secret|must[- ]see|wtf|omg)\b", re.I)
SUBSTANCE = re.compile(r"github\.com|arxiv\.org|slides|paper|docs\.|blog\.|\bcode\b|repo", re.I)
CHAPTER = re.compile(r"^\s*\(?((?:\d{1,2}:)?\d{1,2}:\d{2})\)?\s*[-–—:]?\s*(\S.*)$")
YT_LINK = re.compile(r'(?:youtube\.com/watch\?v=|youtu\.be/|youtube\.com/live/|youtube\.com/embed/)([A-Za-z0-9_-]{11})')
NOW = dt.datetime.now(dt.timezone.utc)


def get(url):
    r = subprocess.run(['curl', '-sL', '--compressed', '-m', '25', '-A', 'Mozilla/5.0', url],
                       capture_output=True, text=True)
    return r.stdout


def seconds(ts):
    parts = [int(p) for p in ts.split(':')]
    total = 0
    for p in parts:
        total = total * 60 + p
    return total


def channel_feed(cid):
    try:
        root = ET.fromstring(get(f'https://www.youtube.com/feeds/videos.xml?channel_id={cid}'))
    except ET.ParseError:
        return None
    vids = []
    for e in root.findall('a:entry', NS):
        g = e.find('m:group', NS)
        stats = g.find('m:community/m:statistics', NS)
        rating = g.find('m:community/m:starRating', NS)
        vids.append(dict(
            id=e.findtext('yt:videoId', '', NS), title=e.findtext('a:title', '', NS),
            channel=e.findtext('a:author/a:name', '', NS),
            published=dt.datetime.fromisoformat(e.findtext('a:published', '', NS)),
            views=int(stats.get('views')) if stats is not None else 0,
            likes=int(rating.get('count')) if rating is not None else 0,
            description=g.findtext('m:description', '', NS) or ''))
    return vids


def chapters(desc):
    out = []
    for line in desc.splitlines():
        m = CHAPTER.match(line)
        if m:
            out.append(f'{m.group(1)} {m.group(2).strip()}')
    return out


def is_clip(v):
    text = (v['title'] + ' ' + v['description']).lower()
    return '#shorts' in text or bool(re.search(r'#\w+', v['title']))


def score(v, median_views, cfg):
    age = max((NOW - v['published']).total_seconds() / 86400, 0.1)
    like_rate = v['likes'] / v['views'] if v['views'] else 0
    chs = chapters(v['description'])
    s = 0.0
    if age >= cfg['min_age_days_for_like_rate']:
        s += min(like_rate / cfg['like_rate_benchmark'], 2) * 1.5      # up to 3
    vs_median = v['views'] / median_views if median_views else 0
    s += min(vs_median, 3)                                              # up to 3
    s += min(len(chs), 5) * 0.4                                         # up to 2
    s += min(len(SUBSTANCE.findall(v['description'])), 3) * 0.33        # up to 1
    s -= 2 * len(HYPE.findall(v['title']))
    return dict(score=round(s, 2), age_days=round(age, 1), like_rate=round(like_rate, 4),
                vs_channel_median=round(vs_median, 2), chapters=chs,
                approx_length=(chs[-1].split()[0] + '+') if chs else None)


def recent_text_items(url, window):
    """Yield (link_text_blob) for feed items published inside the window."""
    body = get(url)
    for item in re.split(r'<item[\s>]|<entry[\s>]', body)[1:]:
        m = re.search(r'<(?:pubDate|published|updated)>([^<]+)<', item)
        if not m:
            continue
        raw = m.group(1).strip()
        try:
            when = parsedate_to_datetime(raw) if raw[:3].isalpha() else dt.datetime.fromisoformat(raw.replace('Z', '+00:00'))
        except (ValueError, TypeError):
            continue
        if when.tzinfo is None:
            when = when.replace(tzinfo=dt.timezone.utc)
        if NOW - when <= window:
            yield item


def main():
    yt = yaml.safe_load(open(sys.argv[1]))
    src = yaml.safe_load(open(sys.argv[2]))
    cfg = yt['scoring']
    window = dt.timedelta(days=cfg['window_days'])

    videos, health = {}, {}
    for ch in yt['channels']:
        vs = channel_feed(ch['id'])
        if vs is None:
            health[ch['name']] = 'feed failed'
            continue
        med = statistics.median([v['views'] for v in vs]) if vs else 0
        recent = [v for v in vs if NOW - v['published'] <= window]
        clips = [v for v in recent if is_clip(v)]
        health[ch['name']] = f'{len(recent)} videos in window, {len(clips)} clips/Shorts skipped'
        for v in recent:
            if is_clip(v):
                continue
            v.update(score(v, med, cfg))
            v['score'] = round(v['score'] + (ch.get('weight', 1) - 1) * 0.5, 2)
            v.update(listed_channel=ch['name'], self_feed=ch.get('self_feed'), cited_by=[])
            videos[v['id']] = v

    # Citations from the text sources' recent items
    text_feeds = [(s['name'], s['url']) for tier in ('daily', 'primary_daily', 'weekly')
                  for s in src.get(tier, []) if s.get('type') in ('rss', 'atom') and s.get('url')]
    seen_urls = set()
    for name, url in text_feeds:
        if url in seen_urls:
            continue
        seen_urls.add(url)
        for item in recent_text_items(url, window):
            for vid in set(YT_LINK.findall(item)):
                v = videos.get(vid)
                if v is None:
                    o = get('https://www.youtube.com/oembed?format=json&url=' + quote(f'https://www.youtube.com/watch?v={vid}'))
                    try:
                        o = json.loads(o)
                    except ValueError:
                        continue
                    v = videos[vid] = dict(id=vid, title=o.get('title', ''), channel=o.get('author_name', ''),
                                           listed_channel=None, self_feed=None, cited_by=[], score=0.0,
                                           views=None, likes=None, published=None, description='',
                                           chapters=[], approx_length=None)
                owner = v['channel'].lower()
                if url == v.get('self_feed') or owner in name.lower() or name.lower() in owner:
                    continue  # a source linking its own videos isn't an endorsement
                if name not in v['cited_by']:
                    v['cited_by'].append(name)
                    v['score'] = round(v['score'] + cfg['citation_bonus'], 2)

    ranked = sorted(videos.values(), key=lambda v: v['score'], reverse=True)[:cfg['max_candidates']]
    for v in ranked:
        v['url'] = f"https://www.youtube.com/watch?v={v['id']}"
        v['published'] = v['published'].isoformat() if v.get('published') else None
        v['description'] = v['description'][:700]
        v.pop('self_feed', None)
    json.dump(dict(generated=NOW.isoformat(), channel_health=health, candidates=ranked), sys.stdout, indent=1)


if __name__ == '__main__':
    main()
