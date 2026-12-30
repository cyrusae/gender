"""Exploratory (PI request 2026-12-29): rerun gg_dump.py's Spanish procedure (bugs-fixed inputs,
14 and 28 iterations) with tío and femenino added to the dumped words, so omrani_table2.py can
score the released (tio, femenina) and corrected (tío, femenino) lists from the same erasure.
The erasure is fitted on noun pairs only, so the attribute list changes only the scoring.
Writes to results/omrani_table2/es_rerun/ (results/gg_dump_es/ is left as it is).

    uv run --no-project --python 3.12 --with numpy,scipy,scikit-learn,pandas,openpyxl,statsmodels,\
matplotlib,nbconvert,ipykernel python embeddings/scripts/omrani_table2_es_rerun.py 14 28
"""

import sys
from pathlib import Path

import gg_dump  # appends --minfix to argv before importing gg_heldout, as gg_dump.py's own runs
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "embeddings/results/omrani_table2/es_rerun"

if __name__ == "__main__":
    iters = [int(a) for a in sys.argv[1:] if a != "--minfix"]
    nouns = pd.read_csv(ROOT / "embeddings/results/gvalnorm_es/gvalnorm_nouns.csv")
    words = sorted(set(nouns["lemma"]) | {"tío", "femenino"})
    for n in iters:
        gg_dump.run("es", n, words, out=OUT)
    print("=== OMRANI_TABLE2 ES RERUN done", flush=True)
