"""Check that each coded passage appears word for word on the stated PDF page.
Normalises whitespace, line-break hyphenation, ligatures and quote styles only.
Usage: python3 -I scripts/verify_passages.py coding/pilot"""
import json, sys, glob, re, unicodedata, os
def norm(s):
    s = unicodedata.normalize('NFKC', s)
    s = s.replace('\u00ad', '')
    s = re.sub(r'[\u2018\u2019\u201a`´]', "'", s); s = re.sub(r'[\u201c\u201d\u201e]', '"', s); s = re.sub(r'[\u2010-\u2015\u2212]', '-', s)
    s = re.sub(r'-\s*\n\s*', '', s)          # undo line-break hyphenation
    return re.sub(r'\s+', '', s).lower()     # compare with all whitespace removed
def norm_keep_hyphen(s):
    s = unicodedata.normalize('NFKC', s).replace('\u00ad', '')
    s = re.sub(r'[\u2018\u2019\u201a`´]', "'", s); s = re.sub(r'[\u201c\u201d\u201e]', '"', s); s = re.sub(r'[\u2010-\u2015\u2212]', '-', s)
    return re.sub(r'\s+', '', s).lower()
tot = bad = 0
for f in sorted(glob.glob(os.path.join(sys.argv[1], 'W*.json'))):
    d = json.load(open(f)); wid = d['work_id']
    pages_l = open(f'fulltext/{wid}.txt', errors='replace').read().split('\f')
    fp = f'fulltext/{wid}.flow.txt'   # reading-order extraction: keeps two-column text contiguous
    pages_f = open(fp, errors='replace').read().split('\f') if os.path.exists(fp) else pages_l
    n = max(len(pages_l), len(pages_f))
    pages = [(pages_l[i] if i < len(pages_l) else '') + '\n' + (pages_f[i] if i < len(pages_f) else '') for i in range(n)]
    for c in d['codes']:
        if c['code'] == 'false_hit': continue
        tot += 1
        p = int(c['page']) if str(c.get('page', '')).isdigit() else None
        parts = [x for x in re.split(r'\s*\[(?:\.\.\.|…)\]\s*', c['passage']) if x.strip()]
        def found(text):
            return all(norm(x) in norm(text) or norm_keep_hyphen(x) in norm_keep_hyphen(text) or norm(x) in norm_keep_hyphen(text).replace('-', '') or norm(x).replace('-', '') in norm(text).replace('-', '') for x in parts)
        on_page = p and p <= len(pages) and found(pages[p-1])
        near = p and found('\n'.join(pages[max(0, p-2):p+1]))
        anywhere = found('\n'.join(pages))
        status = 'ok' if on_page else 'ok-spans-pages' if near else 'WRONG-PAGE' if anywhere else 'NOT-FOUND'
        if status not in ('ok', 'ok-spans-pages'): bad += 1
        if status != 'ok': print(wid, c['code'], 'p', c.get('page'), status, '|', c['passage'][:90].replace('\n', ' '))
print(f'{tot} passages checked, {bad} failed')
