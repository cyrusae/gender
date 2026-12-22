"""Plural intrusion for person nouns and the plural P2 (paper B; docs/persons-plurals-prereg.md).
Committed with the adoption record before any score. Reuses the plurals study's ranking (rr) and
measures; everything not stated here is as wordpair_plurals.py.

Nouns: data/wp_persons_plurals_b_v0.csv, usable rows, groups person / occupation / identity.
  singular arm (PQ1):  EN[noun] - EN[cue] + T[cue form]
  plural arm (PQ2):    EN[noun pl] - EN[cue] + T[cue plural form]
Bootstrap 10,000 (seed 0): cue draws (gendered pairs, invariant cues; each arm its own cue set) once
per draw, shared by the groups; nouns resampled within group; PP2 = person - occupation within a draw.
Sets: all usable nouns; no flagged nouns (sensitivity). Sum version (S_sum_intrusion) in the output.

A target form identical to the cue form gets RR 0 (the cue is removed from the ranking), as in the
singular person study; found by the pre-stated check below (ES lógica, bruta, curiosa, sospechosa).

Pre-stated check (PLURALS_CHECK=1): singular arm only, target vocabulary 50k, nouns = frozen singular
list (both singulars in 50k, English gloss in 200k), feminine cues: the per-group mean intrusion must
equal results/wordpair_persons{,_fr,_it}/p1_p2.csv ("all" rows).

    B_LANGS="es fr it" uv run --no-project --python 3.12 --with numpy,pandas python embeddings/scripts/wordpair_persons_plurals.py
"""

import json
import os
from pathlib import Path

import numpy as np
import pandas as pd
import wordpair_plurals as wp
from zhou_shift import B_LANGS, Z, frozen_cues, load_vec

ROOT = Path(__file__).resolve().parents[1]
CHECK = os.environ.get("PLURALS_CHECK") == "1"
NV = 50_000 if CHECK else 200_000
OUT = ROOT / "results/wordpair_persons_plurals"
N_BOOT, SEED, FLOOR = 10_000, 0, 20
GROUPS = ("person", "occupation", "identity")
FLAGS = ["fem_also_noun", "masc_also_noun", "language_name", "masc_identical_en", "place_name"]
KEYS = ["Q1_gender_level_intrusion", "Q4_plural_intrusion", "S_sum_intrusion"]


def pna(lo, hi):
    return "present" if lo > 0 else "absent" if hi < 0 else "inconclusive"


def pp2(lo, hi):
    return (
        "occupations intrude more"
        if hi < 0
        else "persons intrude more"
        if lo > 0
        else "no clear difference"
    )


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    en, en_w2i = load_vec(Z / "data/wiki.multi.en.vec.txt", nmax=200000)
    cues = frozen_cues(ROOT)
    pcues = pd.concat([pd.read_csv(ROOT / f"data/{f}", keep_default_na=False, dtype=str)
                       for f in ("wp_plural_cues_v0.csv", "wp_plural_cues_it_v0.csv")], ignore_index=True)  # fmt: skip
    pl_all = pd.read_csv(
        ROOT / "data/wp_persons_plurals_b_v0.csv", keep_default_na=False, dtype=str
    )
    rng = np.random.default_rng(SEED)
    summary, verdicts, info = [], [], {}
    for lang in B_LANGS:
        T, w2i = load_vec(Z / f"data/wiki.multi.{lang}.vec.txt", nmax=NV)
        wp.Tn_raw = T
        Tn = T / np.linalg.norm(T, axis=1, keepdims=True)
        fz = pd.read_csv(
            ROOT / f"data/wp_persons_{lang}_frozen_v1.csv", keep_default_na=False, dtype=str
        )
        if CHECK:
            nouns = fz[fz.en.isin(en_w2i) & fz.masc.isin(w2i) & fz.fem.isin(w2i)].reset_index(
                drop=True
            )
            nouns = nouns.assign(masc_pl=nouns.masc, fem_pl=nouns.fem)
        else:
            p = pl_all[(pl_all.lang == lang) & (pl_all.usable == "True")]
            nouns = p.merge(
                fz[["masc", "fem"] + FLAGS], on=["masc", "fem"], validate="1:1"
            ).reset_index(drop=True)
            assert len(nouns) == len(p)
        cs = cues[(cues.lang == lang) & (cues.subset == "primary")]
        G = cs[cs.type == "gendered"].reset_index(drop=True)
        I = cs[cs.type == "invariant"].reset_index(drop=True)
        fidx = np.array(
            [[w2i[r[c]] for c in ("masc", "masc_pl", "fem", "fem_pl")] for _, r in nouns.iterrows()]
        )

        def table(cue_rows, form_col, noun_col):
            q = [
                (o, c, x) for c, x in zip(cue_rows.en, cue_rows[form_col]) for o in nouns[noun_col]
            ]
            fi = np.tile(fidx, (len(cue_rows), 1))
            out = wp.rr(en, en_w2i, Tn, w2i, q, fi)
            # The cue form is removed from the ranking, so a target form identical to the cue (lógica, bruta,
            # curiosa...) cannot be retrieved: RR 0, as wordpair_persons. wp.rr would rank the cue itself
            # (never arises for the plurals study's occupations).
            out[fi == np.array([w2i[x] for _, _, x in q])[:, None]] = 0.0
            return out.reshape(len(cue_rows), len(nouns), 4)

        if CHECK:
            F = table(G, "fem", "en")
            I_ = F[..., 0] - F[..., 2]
            sfx = "" if lang == "es" else f"_{lang}"
            ref = pd.read_csv(ROOT / f"results/wordpair_persons{sfx}/p1_p2.csv")
            ref = ref[ref["set"] == "all"].set_index("measure").value
            for g in GROUPS:
                v = I_[:, (nouns.group == g).to_numpy()].mean()
                print(
                    f"CHECK {lang} {g}: {v:.6f} vs p1_p2 {ref[g]:.6f}  {'OK' if abs(v - ref[g]) < 1e-9 else 'MISMATCH'}"
                )
            continue
        pc = pcues[pcues.lang == lang]
        Gp = G.merge(
            pc[pc.type == "gendered"][["masc", "masc_pl", "fem_pl"]], on="masc", how="left"
        )
        Ip = I.merge(pc[pc.type == "invariant"][["masc", "masc_pl"]], on="masc", how="left")
        Gq = Gp[Gp.masc_pl.isin(w2i) & Gp.fem_pl.isin(w2i)].reset_index(drop=True)
        Iq = Ip[Ip.masc_pl.isin(w2i)].reset_index(drop=True)
        R = {"sg": {"m": table(G, "masc", "en"), "f": table(G, "fem", "en"), "inv": table(I, "masc", "en")},
             "pl": {"m": table(Gq, "masc_pl", "en_pl"), "f": table(Gq, "fem_pl", "en_pl"),
                    "inv": table(Iq, "masc_pl", "en_pl")}}  # fmt: skip
        nouns[["masc", "fem", "group"]].to_csv(OUT / f"nouns_{lang}.csv", index=False)
        clean = ~nouns[FLAGS].eq("True").any(axis=1).to_numpy()
        info[lang] = {
            "n_gendered": len(G),
            "n_invariant": len(I),
            "n_gendered_plural": len(Gq),
            "n_invariant_plural": len(Iq),
        }
        for tag, keep in (("all", np.ones(len(nouns), bool)), ("no flagged nouns", clean)):
            gix = {g: np.flatnonzero((nouns.group == g).to_numpy() & keep) for g in GROUPS}
            info[lang][tag] = {g: len(ix) for g, ix in gix.items()}

            def meas(gi, ii, gq, iq, oix):
                out = {}
                for g, oi in oix.items():
                    a = wp.measures({"sg": R["sg"]}, gi, ii, oi)
                    a.update(wp.measures({"pl": R["pl"]}, gq, iq, oi))
                    out.update({f"{g}|{k}": v for k, v in a.items()})
                for k in KEYS:
                    out[f"person-occupation|{k}"] = out[f"person|{k}"] - out[f"occupation|{k}"]
                return out

            pt = meas(
                np.arange(len(G)), np.arange(len(I)), np.arange(len(Gq)), np.arange(len(Iq)), gix
            )
            B = [meas(rng.integers(0, len(G), len(G)), rng.integers(0, len(I), len(I)),
                      rng.integers(0, len(Gq), len(Gq)), rng.integers(0, len(Iq), len(Iq)),
                      {g: rng.choice(ix, len(ix)) for g, ix in gix.items()}) for _ in range(N_BOOT)]  # fmt: skip
            B = pd.DataFrame(B)
            for k, v in pt.items():
                lo, hi = np.percentile(B[k], [2.5, 97.5])
                summary.append(
                    {"lang": lang, "set": tag, "measure": k, "value": v, "lo": lo, "hi": hi}
                )
            S = {r["measure"]: r for r in summary if r["lang"] == lang and r["set"] == tag}
            n = info[lang][tag]
            v = {"lang": lang, "set": tag, "role": "primary" if lang == "es" else "replication",
                 "n_person": n["person"], "n_occupation": n["occupation"],
                 "floor_met": n["person"] >= FLOOR and n["occupation"] >= FLOOR}  # fmt: skip
            for g in ("person", "occupation"):
                for q, k in (("PQ1", "Q1_gender_level_intrusion"), ("PQ2", "Q4_plural_intrusion")):
                    v[f"{q}_{g}"] = pna(S[f"{g}|{k}"]["lo"], S[f"{g}|{k}"]["hi"])
            for q, k in (("PP2a", "Q1_gender_level_intrusion"), ("PP2b", "Q4_plural_intrusion")):
                r = S[f"person-occupation|{k}"]
                v[q] = pp2(r["lo"], r["hi"])
            verdicts.append(v)
        print("done", lang, flush=True)
    if CHECK:
        return
    pd.DataFrame(summary).to_csv(OUT / "summary.csv", index=False)
    pd.DataFrame(verdicts).to_csv(OUT / "verdicts.csv", index=False)
    json.dump(info, open(OUT / "info.json", "w"), indent=1, ensure_ascii=False)
    with pd.option_context("display.width", 250):
        print(pd.DataFrame(verdicts).to_string(index=False))
    print("=== WPPP done")


if __name__ == "__main__":
    main()
