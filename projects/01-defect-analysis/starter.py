"""Project 1 — Defect Analysis: starter code.

Gets you through loading, cleaning, and feature screening.
Modeling, figures, and conclusions are yours to build on top.

Setup:
    pip install pandas numpy scipy scikit-learn matplotlib seaborn
    Place secom.data and secom_labels.data in ./data/
"""
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

DATA_DIR = Path(__file__).parent / "data"


def load_secom():
    X = pd.read_csv(DATA_DIR / "secom.data", sep=r"\s+", header=None)
    X.columns = [f"sensor_{i}" for i in range(X.shape[1])]
    y = pd.read_csv(
        DATA_DIR / "secom_labels.data", sep=r"\s+", header=None,
        names=["label", "timestamp_str"],
    )
    y["timestamp"] = pd.to_datetime(y["timestamp_str"], dayfirst=True)
    # SECOM convention: -1 = pass, 1 = fail. Recode fail=1, pass=0.
    y["fail"] = (y["label"] == 1).astype(int)
    return X, y[["fail", "timestamp"]]


def clean(X: pd.DataFrame, max_missing: float = 0.40) -> pd.DataFrame:
    keep = X.columns[X.isna().mean() <= max_missing]
    X = X[keep]
    X = X.loc[:, X.std(skipna=True) > 0]          # drop constant sensors
    X = X.fillna(X.median())
    print(f"After cleaning: {X.shape[1]} of 590 sensors kept")
    return X


def screen_features(X: pd.DataFrame, fail: pd.Series, top_n: int = 40) -> pd.DataFrame:
    """Welch t-test per sensor between fail and pass groups."""
    rows = []
    for col in X.columns:
        t, p = stats.ttest_ind(X.loc[fail == 1, col], X.loc[fail == 0, col],
                               equal_var=False)
        rows.append((col, abs(t), p))
    out = (pd.DataFrame(rows, columns=["sensor", "abs_t", "p_value"])
           .sort_values("abs_t", ascending=False)
           .reset_index(drop=True))
    return out.head(top_n)


if __name__ == "__main__":
    X, y = load_secom()
    print(f"Loaded {X.shape[0]} units, fail rate = {y['fail'].mean():.1%}")
    Xc = clean(X)
    top = screen_features(Xc, y["fail"])
    print(top.head(10).to_string(index=False))
    # --- Your work starts here ---
    # 1. Train/test split (stratify on y['fail'])
    # 2. LogisticRegression(class_weight='balanced') on the top sensors
    # 3. classification_report, confusion matrix, ROC curve
    # 4. Save figures to ./figures/ and write CONCLUSIONS.md
