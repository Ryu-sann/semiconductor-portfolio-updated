"""Project 3 - Yield Optimization: full analysis.

Question: if engineering effort can only go to a handful of parameters, which
sensors should be investigated first - and how much do different ranking
methods actually agree?

Methods compared:
  A  point-biserial correlation with the fail label
  B  Welch t-test |t| (effect size screen)
  C  random forest impurity importance
  D  permutation importance on a held-out split (the most trustworthy of the four)

Then: rank-agreement (Spearman + top-15 overlap), a stability check by
re-running the forest under 5 random seeds, and decile failure-rate curves
for the top consensus sensors.

Outputs: figures/*.png, ranking_comparison.csv, results.json
"""
from __future__ import annotations

import json
from itertools import combinations
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance
from sklearn.model_selection import train_test_split

HERE = Path(__file__).parent
DATA_DIR = HERE / "data"
FIG_DIR = HERE / "figures"
FIG_DIR.mkdir(exist_ok=True)

RANDOM_STATE = 42
TOP_K = 15


def load_and_clean(max_missing: float = 0.40):
    X = pd.read_csv(DATA_DIR / "secom.data", sep=r"\s+", header=None)
    X.columns = [f"sensor_{i}" for i in range(X.shape[1])]
    y = pd.read_csv(DATA_DIR / "secom_labels.data", sep=r"\s+", header=None,
                    names=["label", "timestamp_str"])
    fail = (y["label"] == 1).astype(int)
    X = X.loc[:, X.isna().mean() <= max_missing]
    X = X.loc[:, X.std(skipna=True) > 0]
    X = X.fillna(X.median())
    return X, fail


def main() -> None:
    results: dict = {}
    X, fail = load_and_clean()
    results["setup"] = {
        "units": int(len(X)), "sensors_after_cleaning": int(X.shape[1]),
        "fail_rate_pct": round(float(100 * fail.mean()), 2),
        "fails": int(fail.sum()),
    }
    print(results["setup"])

    # ---- A: correlation ----------------------------------------------------
    corr = X.apply(lambda c: stats.pointbiserialr(fail, c)[0]).abs()
    corr = corr.sort_values(ascending=False).rename("abs_pointbiserial_r")

    # ---- B: t-test ---------------------------------------------------------
    tt = X.apply(lambda c: abs(stats.ttest_ind(c[fail == 1], c[fail == 0],
                                               equal_var=False)[0]))
    tt = tt.sort_values(ascending=False).rename("abs_t")

    # ---- C/D: forest -------------------------------------------------------
    Xtr, Xte, ytr, yte = train_test_split(
        X, fail, test_size=0.30, stratify=fail, random_state=RANDOM_STATE)
    rf = RandomForestClassifier(n_estimators=300, class_weight="balanced_subsample",
                                min_samples_leaf=2, random_state=RANDOM_STATE,
                                n_jobs=-1).fit(Xtr, ytr)
    rf_imp = pd.Series(rf.feature_importances_, index=X.columns,
                       name="rf_importance").sort_values(ascending=False)
    perm = permutation_importance(rf, Xte, yte, n_repeats=8,
                                  scoring="roc_auc",
                                  random_state=RANDOM_STATE, n_jobs=-1)
    perm_s = pd.Series(perm.importances_mean, index=X.columns,
                       name="perm_importance").sort_values(ascending=False)
    results["forest_test_roc_auc"] = round(
        float(__import__("sklearn.metrics", fromlist=["roc_auc_score"]).roc_auc_score(
            yte, rf.predict_proba(Xte)[:, 1])), 4)

    rankings = {"correlation": corr, "ttest": tt,
                "rf_impurity": rf_imp, "permutation": perm_s}

    # ---- rank agreement ----------------------------------------------------
    rank_df = pd.DataFrame({k: v.rank(ascending=False) for k, v in rankings.items()})
    spearman = {}
    overlap = {}
    for a, b in combinations(rankings, 2):
        rho, p = stats.spearmanr(rank_df[a], rank_df[b])
        spearman[f"{a}__{b}"] = round(float(rho), 3)
        sa = set(rankings[a].head(TOP_K).index)
        sb = set(rankings[b].head(TOP_K).index)
        overlap[f"{a}__{b}"] = len(sa & sb)
    results["rank_agreement"] = {
        "spearman_full_442_sensors": spearman,
        f"top{TOP_K}_overlap_counts": overlap,
    }
    print(json.dumps(results["rank_agreement"], indent=2))

    top_table = pd.DataFrame({f"{k}_top{TOP_K}": list(v.head(TOP_K).index)
                              for k, v in rankings.items()})
    top_table.index = range(1, TOP_K + 1)
    top_table.to_csv(HERE / "ranking_comparison.csv")
    print(top_table.to_string())

    # ---- consensus ---------------------------------------------------------
    counts: dict[str, int] = {}
    for v in rankings.values():
        for s in v.head(TOP_K).index:
            counts[s] = counts.get(s, 0) + 1
    consensus = (pd.Series(counts, name="methods_agreeing")
                 .sort_values(ascending=False))
    consensus_df = pd.DataFrame({"methods_agreeing": consensus})
    for k, v in rankings.items():
        consensus_df[f"rank_{k}"] = [int(v.rank(ascending=False)[s]) for s in consensus.index]
    consensus_df.to_csv(HERE / "consensus_sensors.csv")
    results["consensus"] = {
        "sensors_in_any_top15": int(len(consensus)),
        "max_possible_if_perfect_agreement": TOP_K,
        "in_all_4_methods": list(consensus[consensus == 4].index),
        "in_3_or_more": list(consensus[consensus >= 3].index),
        "table": consensus_df.head(20).to_dict(orient="index"),
    }
    print(json.dumps({k: results["consensus"][k] for k in
                      ["sensors_in_any_top15", "in_all_4_methods", "in_3_or_more"]},
                     indent=2))

    # ---- forest stability across seeds -------------------------------------
    seed_sets = []
    for seed in [0, 1, 2, 3, 4]:
        Xa, Xb, ya, yb = train_test_split(X, fail, test_size=0.30,
                                          stratify=fail, random_state=seed)
        m = RandomForestClassifier(n_estimators=300,
                                   class_weight="balanced_subsample",
                                   min_samples_leaf=2, random_state=seed,
                                   n_jobs=-1).fit(Xa, ya)
        s = pd.Series(m.feature_importances_, index=X.columns)
        seed_sets.append(set(s.sort_values(ascending=False).head(TOP_K).index))
    pair_overlaps = [len(a & b) for a, b in combinations(seed_sets, 2)]
    stable_core = set.intersection(*seed_sets)
    results["forest_rank_stability"] = {
        "seeds": 5,
        "mean_top15_overlap_between_seed_pairs": round(float(np.mean(pair_overlaps)), 2),
        "min_overlap": int(min(pair_overlaps)), "max_overlap": int(max(pair_overlaps)),
        "sensors_in_all_5_seed_top15": sorted(stable_core),
    }
    print(results["forest_rank_stability"])

    # ---- decile curves for top consensus sensors ---------------------------
    picks = list(consensus[consensus >= 3].index)[:3]
    if len(picks) < 3:
        picks = (picks + [s for s in perm_s.head(6).index if s not in picks])[:3]
    results["decile_sensors"] = picks

    decile_out = {}
    fig, axes = plt.subplots(1, len(picks), figsize=(4.2 * len(picks), 4))
    axes = np.atleast_1d(axes)
    for ax, s in zip(axes, picks):
        bins = pd.qcut(X[s], 10, labels=False, duplicates="drop")
        g = pd.DataFrame({"bin": bins, "fail": fail}).groupby("bin")["fail"]
        rate = 100 * g.mean()
        n = g.size()
        ax.bar(rate.index.astype(int) + 1, rate.values, color="#4c72b0")
        ax.axhline(100 * fail.mean(), color="red", ls="--", lw=1,
                   label=f"base rate {100*fail.mean():.1f}%")
        ax.set_title(s, fontsize=10)
        ax.set_xlabel("decile of sensor value (1 = lowest)")
        ax.set_ylabel("failure rate %")
        ax.legend(fontsize=7)
        rho, p = stats.spearmanr(rate.index, rate.values)
        decile_out[s] = {
            "n_bins": int(len(rate)),
            "failure_rate_by_decile_pct": [round(float(v), 2) for v in rate.values],
            "units_per_decile": [int(v) for v in n.values],
            "min_decile_rate_pct": round(float(rate.min()), 2),
            "max_decile_rate_pct": round(float(rate.max()), 2),
            "spread_ratio_max_over_min": (round(float(rate.max() / rate.min()), 2)
                                          if rate.min() > 0 else None),
            "monotonicity_spearman_rho": round(float(rho), 3),
            "monotonicity_p": float(f"{p:.3g}"),
        }
    fig.suptitle("Failure rate across sensor deciles — consensus sensors")
    fig.tight_layout(); fig.savefig(FIG_DIR / "decile_failure_rates.png", dpi=150)
    plt.close(fig)
    results["decile_analysis"] = decile_out
    print(json.dumps(decile_out, indent=2)[:1500])

    # ---- figures -----------------------------------------------------------
    fig, ax = plt.subplots(figsize=(7, 5))
    d = perm_s.head(15).sort_values()
    ax.barh(d.index, d.values, color="#4c72b0")
    ax.set_xlabel("permutation importance (mean drop in test ROC-AUC)")
    ax.set_title("Top 15 sensors — permutation importance (held-out split)")
    fig.tight_layout(); fig.savefig(FIG_DIR / "permutation_importance.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(6, 5))
    keys = list(rankings)
    mat = np.ones((len(keys), len(keys)))
    for i, a in enumerate(keys):
        for j, b in enumerate(keys):
            if i != j:
                mat[i, j] = stats.spearmanr(rank_df[a], rank_df[b])[0]
    im = ax.imshow(mat, cmap="RdYlBu_r", vmin=-1, vmax=1)
    ax.set_xticks(range(len(keys)), keys, rotation=45, ha="right")
    ax.set_yticks(range(len(keys)), keys)
    for i in range(len(keys)):
        for j in range(len(keys)):
            ax.text(j, i, f"{mat[i, j]:.2f}", ha="center", va="center", fontsize=9)
    ax.set_title("Rank agreement between methods (Spearman ρ)")
    fig.colorbar(im, ax=ax, shrink=0.8)
    fig.tight_layout(); fig.savefig(FIG_DIR / "rank_agreement.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 4.5))
    c = consensus.head(20).sort_values()
    ax.barh(c.index, c.values, color="#55a868")
    ax.set_xlabel(f"number of methods ranking the sensor in its top {TOP_K}")
    ax.set_xlim(0, 4)
    ax.set_title("Consensus across four ranking methods")
    fig.tight_layout(); fig.savefig(FIG_DIR / "consensus.png", dpi=150); plt.close(fig)

    with open(HERE / "results.json", "w") as f:
        json.dump(results, f, indent=2)
    print("\nWrote results.json,", len(list(FIG_DIR.glob("*.png"))), "figures")


if __name__ == "__main__":
    main()
