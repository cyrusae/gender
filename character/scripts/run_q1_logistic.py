"""Fit Q1 binomial random-intercept models as a sensitivity analysis.

Usage: python character/scripts/run_q1_logistic.py --input-dir PATH
PATH contains the final writer_*_summary_coded.csv files.
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from run_confirmatory import CELLS, HERE, am
from scipy.optimize import minimize
from scipy.special import expit, log_expit, logsumexp, roots_hermitenorm
from scipy.stats import t

FRAMES = ("writer", "consider")
KEY = ["noun", "lang", "g"]


def prepare(data, stimuli):
    eligible = data[(data.valid.astype(str) == "True") & data.pron.isin(["she", "he"])]
    counts = eligible.groupby(["noun", "modifier", "pron"]).size().unstack(fill_value=0)
    pair_rows, arm_rows = [], []
    for noun, lang, gender in stimuli.itertuples(index=False, name=None):
        for frame in FRAMES:
            foreign, english = am.foreign_arm(frame, lang), am.english_arm(frame, lang)
            if (noun, foreign) in counts.index and (noun, english) in counts.index:
                pair_rows.append((noun, lang, gender, frame, foreign, english))
                arm_rows.append((noun, foreign, frame, lang, gender, True))
                # The Consider English prompt is physically shared across languages.
                baseline = (lang, gender) if frame == "writer" else ("", "")
                arm_rows.append((noun, english, frame, *baseline, False))
    pairs = pd.DataFrame(pair_rows, columns=KEY + ["frame", "foreign", "english"])
    arms = pd.DataFrame(arm_rows, columns=["noun", "modifier", "frame", "lang", "g", "foreign"])
    arms = arms.drop_duplicates().set_index(["noun", "modifier"]).join(counts).sort_index()
    assert arms.index.is_unique
    return pairs, arms


def design(arms):
    """Writer uses arm × gender + language. Consider has one shared English intercept."""
    writer = arms.frame.eq("writer").to_numpy(dtype=float)
    consider = 1 - writer
    foreign = arms.foreign.to_numpy(dtype=float)
    gender = arms.g.map({"f": 0.5, "m": -0.5, "": 0}).to_numpy()
    language = np.column_stack([arms.lang.eq(lang) for lang in am.GLANGS])
    centered_arm = foreign - 0.5
    return np.column_stack(
        [writer, writer[:, None] * language[:, 1:], writer * gender, writer * centered_arm,
         writer * centered_arm * gender, consider, (consider * foreign)[:, None] * language,
         consider * foreign * gender]
    )  # fmt: skip


def derivative(function, params, step=1e-4):
    offsets = np.eye(len(params)) * step
    return np.stack([(function(params + d) - function(params - d)) / (2 * step) for d in offsets],
                    axis=-1)  # fmt: skip


class NounLogistic:
    """Maximum likelihood with adaptive Gauss-Hermite integration by noun."""

    def __init__(self, arms, n_nodes):
        self.x = design(arms)
        self.she = arms.she.to_numpy()[:, None]
        self.he = arms.he.to_numpy()[:, None]
        self.nouns, self.groups = np.unique(
            arms.index.get_level_values("noun"), return_inverse=True
        )
        self.starts = np.r_[0, np.flatnonzero(np.diff(self.groups)) + 1]
        self.nodes, weights = roots_hermitenorm(n_nodes)
        self.weights = weights / weights.sum()

    def posterior_mode(self, fixed, variance):
        n = (self.she + self.he)[:, 0]
        modes = np.zeros(len(self.nouns))
        for _ in range(100):
            probability = expit(fixed + modes[self.groups])
            score = (
                np.add.reduceat(self.she[:, 0] - n * probability, self.starts) - modes / variance
            )
            precision = (
                np.add.reduceat(n * probability * (1 - probability), self.starts) + 1 / variance
            )
            step = np.clip(score / precision, -1, 1)
            if np.abs(step).max() < 1e-9:
                return modes, 1 / np.sqrt(precision)
            modes += step
        raise RuntimeError("Q1 logistic posterior modes did not converge")

    def likelihood(self, params):
        fixed = self.x @ params[:-1]
        sd = np.exp(params[-1])
        modes, scales = self.posterior_mode(fixed, sd**2)
        intercepts = modes[:, None] + scales[:, None] * self.nodes
        eta = fixed[:, None] + intercepts[self.groups]
        log_binomial = self.she * log_expit(eta) + self.he * log_expit(-eta)
        standardized = intercepts / sd
        log_joint = np.add.reduceat(log_binomial, self.starts, axis=0)
        log_joint += (self.nodes**2 - standardized**2) / 2
        log_joint += np.log(scales / sd)[:, None] + np.log(self.weights)
        log_likelihood = logsumexp(log_joint, axis=1)
        posterior = np.exp(log_joint - log_likelihood[:, None])
        residual = self.she - (self.she + self.he) * expit(eta)
        fixed_score = self.x * (residual * posterior[self.groups]).sum(axis=1)[:, None]
        sd_score = (posterior * (standardized**2 - 1)).sum(axis=1)
        return log_likelihood, np.column_stack(
            [np.add.reduceat(fixed_score, self.starts, axis=0), sd_score]
        )

    def fit(self, initial=None):
        def objective(params):
            log_likelihood, scores = self.likelihood(params)
            return -log_likelihood.mean(), -scores.mean(axis=0)

        if initial is None:
            initial = np.zeros(self.x.shape[1] + 1)
        fit = minimize(objective, initial, jac=True, method="BFGS", options={"gtol": 1e-7})
        gradient = np.linalg.norm(fit.jac, ord=np.inf)
        if gradient > 1e-6 or not np.isfinite(fit.fun):
            raise RuntimeError(f"Q1 logistic fit failed: {fit.message}, gradient {gradient:.3g}")
        return fit.x

    def influence(self, params):
        scores = self.likelihood(params)[1]
        information = -derivative(lambda p: self.likelihood(p)[1].sum(axis=0), params)
        information = (information + information.T) / 2
        if np.linalg.eigvalsh(information).min() <= 0:
            raise RuntimeError("Q1 logistic information matrix is not positive definite")
        return np.linalg.solve(information, scores.T).T

    def probabilities(self, params):
        return (
            expit((self.x @ params[:-1])[:, None] + np.exp(params[-1]) * self.nodes) @ self.weights
        )


def probability_effect(model, pairs, arms, support):
    """Apply Q1's language adjustment to marginal predicted shifts on matching rows."""
    support = support.reset_index(drop=True)
    q1_weights = 200 * np.linalg.pinv(am._design(support))[1]
    pair_rows = pairs.merge(support.assign(weight=q1_weights), on=KEY, validate="many_to_one")
    frame_count = pair_rows.groupby(KEY).frame.transform("size")
    weights = (pair_rows.weight / frame_count).to_numpy()
    foreign = arms.index.get_indexer(pd.MultiIndex.from_frame(pair_rows[["noun", "foreign"]]))
    english = arms.index.get_indexer(pd.MultiIndex.from_frame(pair_rows[["noun", "english"]]))
    assert (foreign >= 0).all() and (english >= 0).all()

    def effect(params):
        probability = model.probabilities(params)
        return float(weights @ (probability[foreign] - probability[english]))

    return effect


def interval(estimate, influence):
    n = len(influence)
    se = np.sqrt(n / (n - 1) * (influence**2).sum())
    halfwidth = t.ppf(0.975, n - 1) * se
    return {"est": estimate, "lo95": estimate - halfwidth, "hi95": estimate + halfwidth}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", type=Path, required=True)
    parser.add_argument(
        "--output", type=Path, default=HERE / "results/confirmatory/q1_logistic.csv"
    )
    args = parser.parse_args()
    stimuli = pd.read_csv(HERE / "stimuli/main_writer_v1.csv", keep_default_na=False)
    stimuli = stimuli.loc[
        stimuli.lang.isin(am.GLANGS) & stimuli.gender.isin(["f", "m"]), ["en", "lang", "gender"]
    ]
    prepared, support = {}, {}
    for cell, (model, thinking) in CELLS.items():
        data = pd.read_csv(
            args.input_dir / f"writer_{model}_summary_coded.csv",
            usecols=["noun", "modifier", "thinking", "valid", "pron"],
            keep_default_na=False,
        )
        pairs, arms = prepare(data[data.thinking.astype(str) == str(thinking)], stimuli)
        prepared[cell] = pairs, arms
        support[cell] = pairs[KEY].drop_duplicates()
    common = next(iter(support.values()))
    for cell_support in list(support.values())[1:]:
        common = common.merge(cell_support, on=KEY, validate="one_to_one")

    rows, common_effects, common_influences = [], [], []
    for cell, (pairs, arms) in prepared.items():
        coarse = NounLogistic(arms, 48)
        initial = coarse.fit()
        model = NounLogistic(arms, 96)
        params = model.fit(initial)
        effects = [
            probability_effect(model, pairs, arms, target) for target in (support[cell], common)
        ]
        values = [effect(params) for effect in effects]
        difference = max(abs(value - effect(initial)) for value, effect in zip(values, effects))
        if difference > 0.05:
            raise RuntimeError(f"{cell}: quadrature checks differ by {difference:.3f} points")
        influence = model.influence(params)
        cell_influence, common_influence = [
            influence @ derivative(effect, params) for effect in effects
        ]
        rows.append({"cell": cell, **interval(values[0], cell_influence),
                     "n_nouns": support[cell].noun.nunique(), "n_noun_languages": len(support[cell]),
                     "writer_ratio_of_odds_ratios": np.exp(params[7]),
                     "consider_ratio_of_odds_ratios": np.exp(params[-2]),
                     "noun_intercept_sd": np.exp(params[-1])})  # fmt: skip
        common_effects.append(values[1])
        common_influences.append(pd.Series(common_influence, index=model.nouns))
    pooled_influence = pd.concat(common_influences, axis=1).fillna(0).mean(axis=1).to_numpy()
    rows.insert(0, {"cell": "4-cell average", **interval(np.mean(common_effects), pooled_influence),
                    "n_nouns": common.noun.nunique(), "n_noun_languages": len(common)})  # fmt: skip

    original = pd.read_csv(HERE / "results/confirmatory/confirmatory.csv").set_index("test")
    for row in rows:
        label = "headline (4-cell avg)" if row["cell"] == "4-cell average" else row["cell"]
        previous = original.loc[f"Q1 {label}"]
        assert (row["n_nouns"], row["n_noun_languages"]) == (previous.n_nouns, previous.n_rows)
        row.update({f"original_{key}": previous[key] for key in ("est", "lo95", "hi95")})

    results = pd.DataFrame(rows)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    results.to_csv(args.output, index=False, float_format="%.6f")
    print(results.to_string(index=False, float_format=lambda value: f"{value:.2f}"))


if __name__ == "__main__":
    main()
