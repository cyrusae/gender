"""Freeze the Italian inanimate list (docs/inanimates-it-prereg.md): PI review 2026-12-21 of the four
flagged rows: drop go, aa, bu (junk/loan); keep tè (tea). Everything else kept (flag-only review).

    uv run --no-project --python 3.12 --with pandas python embeddings/scripts/it_inanimates_freeze.py
"""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DROP = {"go", "aa", "bu"}


def main():
    c = pd.read_csv(ROOT / "data/inanimates_it_candidates_v0.csv", keep_default_na=False, dtype=str)
    c["pi_keep"] = ["no" if w in DROP else "yes" for w in c.lemma]
    assert set(c[c.claude_suggest_unverified != ""].lemma) == DROP | {"tè"}
    f = c[c.pi_keep == "yes"].drop(columns=["claude_suggest_unverified", "pi_keep"])
    f.to_csv(ROOT / "data/inanimates_it_frozen_v1.csv", index=False)
    print(len(c), "->", len(f), "| 50k by gender", f[f.in_50k == "True"].gender.value_counts().to_dict())


if __name__ == "__main__":
    main()
