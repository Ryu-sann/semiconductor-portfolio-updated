"""Project 3 — Yield Optimization: starter code.

Three importance methods on cleaned SECOM data.
The comparison, decile plots, and conclusions are yours.
"""
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance
from sklearn.model_selection import train_test_split

DATA_DIR = Path(__file__).parent / "data"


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


def rank_correlation(X, fail):
    r = X.apply(lambda col: stats.pointbiserialr(fail, col)[0])
    return r.abs().sort_values(ascending=False).rename("abs_pointbiserial_r")


def rank_ttest(X, fail):
    t = X.apply(lambda col: abs(stats.ttest_ind(
        col[fail == 1], col[fail == 0], equal_var=False)[0]))
    return t.sort_values(ascending=False).rename("abs_t")


def rank_forest(X, fail, random_state=42):
    Xtr, Xte, ytr, yte = train_test_split(
        X, fail, test_size=0.3, stratify=fail, random_state=random_state)
    rf = RandomForestClassifier(n_estimators=300, class_weight="balanced",
                                random_state=random_state, n_jobs=-1)
    rf.fit(Xtr, ytr)
    imp = pd.Series(rf.feature_importances_, index=X.columns,
                    name="rf_importance").sort_values(ascending=False)
    perm = permutation_importance(rf, Xte, yte, n_repeats=10,
                                  random_state=random_state, n_jobs=-1)
    perm_s = pd.Series(perm.importances_mean, index=X.columns,
                       name="perm_importance").sort_values(ascending=False)
    return imp, perm_s


if __name__ == "__main__":
    X, fail = load_and_clean()
    print(f"{X.shape[1]} sensors after cleaning; fail rate {fail.mean():.1%}")
    corr = rank_correlation(X, fail)
    tt = rank_ttest(X, fail)
    rf_imp, perm_imp = rank_forest(X, fail)
    top = pd.DataFrame({
        "corr_rank": corr.head(15).index,
        "ttest_rank": tt.head(15).index,
        "rf_rank": rf_imp.head(15).index,
        "perm_rank": perm_imp.head(15).index,
    })
    print(top.to_string())
    # --- Your work starts here ---
    # 1. Rank-agreement analysis between methods (e.g., overlap of top-15 sets)
    # 2. Decile failure-rate plots for top 3 consensus sensors
    # 3. CONCLUSIONS.md with prioritized recommendations + caveats
