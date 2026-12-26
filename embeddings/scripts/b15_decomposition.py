"""B15 check (2026-12-26; open item from citation-audit/novelty.md §8): split Table 2's EN->ES/FR "gain" into the
part from queries dropped at 50k (their gold translations are outside the first 50k target words) and the part
from fewer candidates. Original MUSE space; nearest neighbour by cosine, as zhou_sec43_44.py.

    uv run --no-project --python 3.12 --with numpy,pandas,scikit-learn python embeddings/scripts/b15_decomposition.py
"""
import csv
from pathlib import Path

import numpy as np
from zhou_shift import Z, load_vec
from zhou_sec43_44 import DD
def unit(X): return X/np.linalg.norm(X,axis=1,keepdims=True)
OUT = Path(__file__).resolve().parents[1] / "results/zhou_sec43_44/b15_decomposition.csv"
rows = []
en, ew = load_vec(Z/"data/wiki.multi.en.vec.txt", nmax=200000)
for lang in ("es","fr"):
    T, tw = load_vec(Z/f"data/wiki.multi.{lang}.vec.txt", nmax=200000)
    pairs=[l.split() for l in open(DD/f"en-{lang}.5000-6500.txt",encoding="utf-8")]
    def run(nc, qset=None):
        tw_c={w:i for w,i in tw.items() if i<nc}
        gold={}
        for a,b in pairs:
            if a in ew and b in tw_c: gold.setdefault(a,set()).add(tw_c[b])
        q=[w for w in gold if qset is None or w in qset]
        Tn=unit(T[:nc]); h=0
        for i in range(0,len(q),512):
            Q=unit(en[[ew[w] for w in q[i:i+512]]]); top=np.argmax(Q@Tn.T,axis=1)
            h+=sum(t in gold[w] for w,t in zip(q[i:i+512],top))
        return 100*h/len(q), len(q), set(gold)
    p200,n200,g200=run(200000); p50,n50,g50=run(50000)
    p200c,n200c,_=run(200000,g50)
    rows.append({"dir": f"en-{lang}", "p1_200k_all": p200, "n_200k": n200, "p1_200k_on_50k_queries": p200c, "p1_50k": p50, "n_50k": n50})
    print(f"en-{lang}: 200k cand {p200:.2f} (n={n200}) | 50k cand {p50:.2f} (n={n50}) | 200k cand on the 50k query set {p200c:.2f} (n={n200c})")
with open(OUT, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
