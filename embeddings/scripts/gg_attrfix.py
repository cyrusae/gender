"""Exploratory (PI request 2026-12-21): do Omrani Sabbaghi & Caliskan's Spanish results change with the
attribute-word corrections? Their notebook as released (lang "es"; num_iter 14 = notebook default, 28 = the
iteration their tables match, O6), with one cell appended that recomputes, with their own perform_weat,
GG-WEAT (masc vs fem nouns, man vs wom) and GenS (sci vs hum, man vs wom) before and after erasure for four
attribute variants:
  released  : tio, femenina   (their list = Zhou et al.'s cell 215; O19)
  tio_fix   : tío, femenina
  fem_fix   : tio, femenino   (Project Implicit's original form; Z37)
  both      : tío, femenino
  pair_dropped : tío, without masculino/femenina (7 + 7; suggested by the citation audit's TODO)
The erasure is fitted on noun pairs only, so it is identical across variants; GenC uses other words.
Their own in-loop numbers (Results table) are recomputed by the notebook as usual and kept for comparison.

Output: results/gg_attrfix_es/scores_iter<n>.json (+ executed notebook).

    uv run --no-project --python 3.12 --with numpy,scipy,scikit-learn,pandas,openpyxl,statsmodels,\
matplotlib,nbconvert,ipykernel python embeddings/scripts/gg_attrfix.py 14 28
"""

import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "embeddings/external/GG_Disentangling"
OUT = ROOT / "embeddings/results/gg_attrfix_es"

CELL = r'''
import json as _json
_v = {"released": (man, wom),
      "tio_fix": ([("tío" if w == "tio" else w) for w in man], wom),
      "fem_fix": (man, [("femenino" if w == "femenina" else w) for w in wom]),
      "both": ([("tío" if w == "tio" else w) for w in man], [("femenino" if w == "femenina" else w) for w in wom]),
      "pair_dropped": ([("tío" if w == "tio" else w) for w in man if w != "masculino"], [w for w in wom if w != "femenina"])}
_out = {"num_iter": num_iter, "man": man, "wom": wom, "variants": {}}
for _k, (_m, _f) in _v.items():
    _miss = [w for w in _m + _f if w not in my_word2id]
    _r = {"missing": _miss}
    for _name, (_t1, _t2) in {"GG": (masc, fem), "GenS": (sci, hum)}.items():
        _b = perform_weat(_t1, _t2, _m, _f, my_embeddings, my_word2id)
        _a = perform_weat(_t1, _t2, _m, _f, WEAT_gender_removed_embeddings_2, my_word2id)
        _r[_name] = {"p_before": float(_b[0]), "d_before": float(_b[1]), "p_after": float(_a[0]), "d_after": float(_a[1])}
    _out["variants"][_k] = _r
    print(_k, _r)
_out["notebook_GG"], _out["notebook_GenS"] = [float(x) for x in d_gg], [float(x) for x in d_gens]
_json.dump(_out, open("attrfix_scores.json", "w"), ensure_ascii=False, indent=1)
'''


def run(n: int) -> None:
    work = OUT / f"work_iter{n}"
    if work.exists():
        shutil.rmtree(work)
    shutil.copytree(SRC, work, symlinks=True, ignore=shutil.ignore_patterns(".git", "__pycache__"))
    nb = json.loads((work / "main.ipynb").read_text())
    cells = nb["cells"]
    i = next(k for k, c in enumerate(cells) if 'if lang == "fr":' in "".join(c["source"]))
    cells.insert(i + 1, {"cell_type": "code", "metadata": {}, "outputs": [], "execution_count": None, "source": f"num_iter = {n}\n"})
    cells.append({"cell_type": "code", "metadata": {}, "outputs": [], "execution_count": None, "source": CELL})
    (work / "main.ipynb").write_text(json.dumps(nb))
    subprocess.run(["jupyter", "nbconvert", "--to", "notebook", "--execute", "main.ipynb",
                    "--ExecutePreprocessor.timeout=-1", "--output", "executed.ipynb"], cwd=work, check=True)  # fmt: skip
    shutil.copy(work / "attrfix_scores.json", OUT / f"scores_iter{n}.json")
    shutil.copy(work / "executed.ipynb", OUT / f"executed_iter{n}.ipynb")
    shutil.rmtree(work)
    print(f"=== ATTRFIX iter{n} done", flush=True)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for n in (int(a) for a in sys.argv[1:]):
        run(n)
    print("=== ATTRFIX ALL done", flush=True)
