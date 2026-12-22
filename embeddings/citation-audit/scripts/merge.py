"""Merge OpenAlex + Semantic Scholar citing lists; dedupe by DOI, arXiv id, normalised title."""
import json, re, csv, sys, unicodedata
oa = json.load(open('raw/openalex_citing_2026-12-21_p1.json'))['results']
s2 = json.load(open('raw/s2_citing_2026-12-21_p1.json'))['data']
def nt(t):
    t = unicodedata.normalize('NFKD', t or '').lower()
    return re.sub(r'[^a-z0-9]+', ' ', t).strip()
def arx(s):
    m = re.search(r'(\d{4}\.\d{4,5})', s or ''); return m.group(1) if m else ''
recs = []
for w in oa:
    doi = (w.get('doi') or '').replace('https://doi.org/', '').lower()
    locs = w.get('locations') or []
    urls = [l.get('pdf_url') or l.get('landing_page_url') for l in locs if l.get('is_oa')]
    ax = arx(doi) if 'arxiv' in doi else ''
    for l in locs:
        u = (l.get('landing_page_url') or '')
        if 'arxiv.org' in u: ax = ax or arx(u)
    recs.append(dict(src='openalex', oa_id=w['id'].split('/')[-1], s2_id='', doi=doi, arxiv=ax, title=w.get('title') or '',
        year=w.get('publication_year'), venue=((w.get('primary_location') or {}).get('source') or {}).get('display_name') or '',
        authors='; '.join(a['author']['display_name'] for a in w.get('authorships', [])[:4]) + (' et al.' if len(w.get('authorships', [])) > 4 else ''),
        type=w.get('type') or '', lang=w.get('language') or '', oa_urls=' | '.join(u for u in urls if u), s2_contexts=0))
for c in s2:
    p = c['citingPaper']; e = p.get('externalIds') or {}
    recs.append(dict(src='s2', oa_id='', s2_id=p.get('paperId') or '', doi=(e.get('DOI') or '').lower(), arxiv=e.get('ArXiv') or '',
        title=p.get('title') or '', year=p.get('year'), venue=p.get('venue') or '',
        authors='; '.join(a['name'] for a in (p.get('authors') or [])[:4]) + (' et al.' if len(p.get('authors') or []) > 4 else ''),
        type=','.join(p.get('publicationTypes') or []), lang='', oa_urls=((p.get('openAccessPdf') or {}).get('url') or ''),
        s2_contexts=len(c.get('contexts') or []), acl=e.get('ACL') or ''))
# union-find on keys
parent = list(range(len(recs)))
def find(i):
    while parent[i] != i: parent[i] = parent[parent[i]]; i = parent[i]
    return i
seen = {}
for i, r in enumerate(recs):
    keys = [('t', nt(r['title']))] if nt(r['title']) else []
    if r['doi']: keys.append(('d', r['doi']))
    if r['arxiv']: keys.append(('a', r['arxiv']))
    for k in keys:
        if k in seen: parent[find(i)] = find(seen[k])
        else: seen[k] = i
groups = {}
for i in range(len(recs)): groups.setdefault(find(i), []).append(recs[i])
out = []
for g in groups.values():
    def pick(f):
        vals = [str(r[f]) for r in g if r.get(f)]
        return vals[0] if vals else ''
    def allv(f):
        return ' | '.join(dict.fromkeys(str(r[f]) for r in g if r.get(f)))
    out.append(dict(title=max((r['title'] for r in g), key=len), authors=pick('authors'), year=min([r['year'] for r in g if r['year']] or ['']),
        venue=allv('venue'), type=allv('type'), lang=pick('lang'), doi=allv('doi'), arxiv=allv('arxiv'), acl=allv('acl'),
        openalex_id=allv('oa_id'), s2_id=allv('s2_id'), sources='+'.join(sorted(set(r['src'] for r in g))),
        n_versions_merged=len(g), s2_contexts=max(r['s2_contexts'] for r in g), oa_urls=allv('oa_urls')))
out.sort(key=lambda r: (str(r['year']), r['title']))
for i, r in enumerate(out, 1): r['work_id'] = f'W{i:03d}'
cols = ['work_id'] + [c for c in out[0] if c != 'work_id']
w = csv.DictWriter(open('raw/merged_candidates.csv', 'w', newline=''), fieldnames=cols); w.writeheader(); w.writerows(out)
from collections import Counter
print(len(out), Counter(r['sources'] for r in out), Counter(str(r['year']) for r in out)); print(Counter(r['lang'] for r in out))
