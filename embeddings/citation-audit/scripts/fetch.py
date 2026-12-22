"""Fetch open-access full text for each merged candidate. Resumable: skips works already in raw/access.csv.
Usage: python3 -I scripts/fetch.py   (run from the output folder)"""
import csv, os, re, subprocess, time, json, urllib.parse
UA = 'Mozilla/5.0 (research-citation-audit; open-access fetch)'
rows = list(csv.DictReader(open('raw/merged_candidates.csv')))
acc_path = 'raw/access.csv'
done = {r['work_id']: r for r in csv.DictReader(open(acc_path))} if os.path.exists(acc_path) else {}
cols = ['work_id', 'status', 'source_url', 'file', 'pages', 'tried']
def save():
    w = csv.DictWriter(open(acc_path, 'w', newline=''), fieldnames=cols); w.writeheader(); w.writerows(done.values())
def get(url, out):
    r = subprocess.run(['curl', '-sL', '-m', '90', '-A', UA, '-o', out, '-w', '%{http_code}', url], capture_output=True, text=True)
    if os.path.exists(out):
        head = open(out, 'rb').read(5)
        if head.startswith(b'%PDF'): return True
        os.remove(out)
    return False
def cands(r):
    c = []
    for a in filter(None, r['acl'].split(' | ')): c.append(f'https://aclanthology.org/{a}.pdf')
    for d in filter(None, r['doi'].split(' | ')):
        if d.startswith('10.18653/v1/'): c.append('https://aclanthology.org/' + d.split('/v1/')[1] + '.pdf')
    for a in filter(None, r['arxiv'].split(' | ')): c.append(f'https://arxiv.org/pdf/{a}')
    for d in filter(None, r['doi'].split(' | ')):
        m = re.match(r'10\.48550/arxiv\.(.+)', d)
        if m: c.append(f'https://arxiv.org/pdf/{m.group(1)}')
    for u in filter(None, r['oa_urls'].split(' | ')):
        if 'arxiv.org/abs/' in u: u = u.replace('/abs/', '/pdf/')
        c.append(u)
    return list(dict.fromkeys(c))
for r in rows:
    wid = r['work_id']
    if wid in done and done[wid]['status'] == 'pdf': continue
    out = f'fulltext/{wid}.pdf'; tried = []; ok = ''
    for u in cands(r):
        tried.append(u)
        if get(u, out): ok = u; break
        time.sleep(1)
    if ok:
        subprocess.run(['pdftotext', '-layout', out, f'fulltext/{wid}.txt'])
        info = subprocess.run(['pdfinfo', out], capture_output=True, text=True).stdout
        m = re.search(r'Pages:\s+(\d+)', info)
        done[wid] = dict(work_id=wid, status='pdf', source_url=ok, file=out, pages=m.group(1) if m else '', tried=' | '.join(tried))
    else:
        done[wid] = dict(work_id=wid, status='unresolved', source_url='', file='', pages='', tried=' | '.join(tried))
    save(); time.sleep(2 if 'arxiv' in ok else 0.5)
from collections import Counter
print(Counter(d['status'] for d in done.values()))
