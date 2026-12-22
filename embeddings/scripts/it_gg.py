"""Paper C, Italian arm: Omrani Sabbaghi & Caliskan (2022) erasure in Italian (docs/inanimates-it-prereg.md,
ADOPTED 2026-12-21, analyses 2-3). Committed before any run. Runs their notebook (lang = "it") in a scratch
copy, as gg_heldout.py / gg_dump.py do for Spanish/French:

- as released: their notebook unchanged except num_iter, plus the held-out cell (gg_heldout.EXTRA)
  -> results/gg_heldout_it/scores_iter<n>.json
- bugs fixed (--minfix patches, gg_heldout.patch): held-out cell + the vector dump for the Glasgow-matched
  Italian nouns (gg_dump.DUMP; word list results/gvalnorm_it/gvalnorm_nouns.csv)
  -> results/gg_minfix_it/scores_iter<n>.json, results/gg_dump_it/vectors_iter<n>.npz

Iterations: 19 (the notebook's Italian default) and 30 (the iteration whose GenS matches the paper's
Italian Table 2 row, -0.01 -> 0.35, p 0.15; iterations 22, 28, 29 round to 0.36 / 0.14).
Then: gvalnorm_omrani.py it 19 30.

    uv run --no-project --python 3.12 --with numpy,scipy,scikit-learn,pandas,openpyxl,statsmodels,\
matplotlib,nbconvert,ipykernel python embeddings/scripts/it_gg.py 19 30
"""

import json
import shutil
import subprocess
import sys
from pathlib import Path

import gg_dump as gd
import gg_heldout as gh
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RES = ROOT / "embeddings/results"


def run(n: int, minfix: bool, words: list) -> None:
    out = RES / ("gg_minfix_it" if minfix else "gg_heldout_it")
    out.mkdir(parents=True, exist_ok=True)
    work = out / f"work_iter{n}"
    if work.exists():
        shutil.rmtree(work)
    shutil.copytree(gh.SRC, work, symlinks=True, ignore=shutil.ignore_patterns(".git", "__pycache__"))
    nb = json.loads((work / "main.ipynb").read_text())
    cells = nb["cells"]
    k = next(k for k, c in enumerate(cells) if 'lang = "es"' in "".join(c["source"]))
    cells[k]["source"] = "".join(cells[k]["source"]).replace('lang = "es"', 'lang = "it"')
    i = next(k for k, c in enumerate(cells) if 'if lang == "fr":' in "".join(c["source"]))
    cells.insert(i + 1, {"cell_type": "code", "metadata": {}, "outputs": [], "execution_count": None, "source": f"num_iter = {n}\n"})
    cells.append({"cell_type": "code", "metadata": {}, "outputs": [], "execution_count": None, "source": gh.EXTRA})
    if minfix:
        (work / "dump_words.json").write_text(json.dumps(words, ensure_ascii=False))
        cells.append({"cell_type": "code", "metadata": {}, "outputs": [], "execution_count": None, "source": gd.DUMP})
        gh.patch(work, cells)
    (work / "main.ipynb").write_text(json.dumps(nb))
    subprocess.run(["jupyter", "nbconvert", "--to", "notebook", "--execute", "main.ipynb",
                    "--ExecutePreprocessor.timeout=-1", "--output", "executed.ipynb"], cwd=work, check=True)  # fmt: skip
    shutil.copy(work / "heldout_scores.json", out / f"scores_iter{n}.json")
    shutil.copy(work / "executed.ipynb", out / f"executed_iter{n}.ipynb")
    if minfix:
        (RES / "gg_dump_it").mkdir(exist_ok=True)
        shutil.copy(work / "vectors.npz", RES / f"gg_dump_it/vectors_iter{n}.npz")
    shutil.rmtree(work)
    print(f"=== ITGG {'minfix' if minfix else 'released'} iter{n} done", flush=True)


if __name__ == "__main__":
    iters = [int(a) for a in sys.argv[1:] if a.isdigit()]
    words = sorted(set(pd.read_csv(RES / "gvalnorm_it/gvalnorm_nouns.csv").lemma))
    for n in iters:
        for minfix in (False, True):
            run(n, minfix, words)
    print("=== ITGG ALL done", flush=True)
