"""Project 1 - Defect Analysis: full analysis.

Runs end-to-end on the UCI SECOM dataset:
  load -> split -> clean (fit on train only) -> screen -> model -> evaluate -> figures

Design note: all cleaning statistics (medians, variance filter) and the
feature screen are fit on the TRAINING split only and then applied to the
test split. Screening on the full dataset before splitting leaks the test
labels into feature selection and inflates the reported metrics.

Usage:
    python analysis.py
Outputs:
    figures/*.png, results.json
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    average_precision_score,
    classification_report,
    confusion_matrix,
    precision_recall_curve,
    roc_auc_score,
    roc_curve,
)
from sklearn.model_selection import StratifiedKFold, cross_val_predict, train_test_split
from sklearn.preprocessing import StandardScaler

HERE = Path(__file__).parent
DATA_DIR = HERE / "data"
FIG_DIR = HERE / "figures"
FIG_DIR.mkdir(exist_ok=True)

RANDOM_STATE = 42
TOP_N = 40
MAX_MISSING = 0.40


# --------------------------------------------------------------------------- #
# Data
# --------------------------------------------------------------------------- #
def load_secom() -> tuple[pd.DataFrame, pd.DataFrame]:
    X = pd.read_csv(DATA_DIR / "secom.data", sep=r"\s+", header=None)
    X.columns = [f"sensor_{i}" for i in range(X.shape[1])]
    y = pd.read_csv(
        DATA_DIR / "secom_labels.data",
        sep=r"\s+",
        header=None,
        names=["label", "date", "time"],
    )
    # The label file quotes the timestamp, so pandas reads it as ONE field.
    y["timestamp"] = pd.to_datetime(y["date"], dayfirst=True)
    y["fail"] = (y["label"] == 1).astype(int)
    return X, y[["fail", "timestamp"]]


def fit_cleaner(X_train: pd.DataFrame, max_missing: float = MAX_MISSING) -> dict:
    """Learn which columns to keep and the medians to impute with, from train only."""
    keep = X_train.columns[X_train.isna().mean() <= max_missing]
    Xk = X_train[keep]
    keep = Xk.columns[Xk.std(skipna=True) > 0]
    medians = X_train[keep].median()
    return {"keep": list(keep), "medians": medians}


def apply_cleaner(X: pd.DataFrame, cleaner: dict) -> pd.DataFrame:
    return X[cleaner["keep"]].fillna(cleaner["medians"])


def screen_features(X: pd.DataFrame, fail: pd.Series, top_n: int = TOP_N) -> pd.DataFrame:
    rows = []
    for col in X.columns:
        a, b = X.loc[fail == 1, col], X.loc[fail == 0, col]
        t, p = stats.ttest_ind(a, b, equal_var=False)
        # Cohen's d (pooled)
        n1, n2 = len(a), len(b)
        sp = np.sqrt(((n1 - 1) * a.var(ddof=1) + (n2 - 1) * b.var(ddof=1)) / (n1 + n2 - 2))
        d = (a.mean() - b.mean()) / sp if sp > 0 else 0.0
        rows.append((col, abs(t), p, d, a.mean(), b.mean()))
    out = pd.DataFrame(
        rows, columns=["sensor", "abs_t", "p_value", "cohens_d", "mean_fail", "mean_pass"]
    ).sort_values("abs_t", ascending=False)
    # Benjamini-Hochberg FDR
    m = len(out)
    ranks = np.arange(1, m + 1)
    p_sorted = out["p_value"].values
    q = p_sorted * m / ranks
    out["q_value"] = np.minimum.accumulate(q[::-1])[::-1]
    return out.reset_index(drop=True).head(top_n), out


# --------------------------------------------------------------------------- #
# Evaluation helpers
# --------------------------------------------------------------------------- #
def metrics_at(y_true, proba, threshold) -> dict:
    pred = (proba >= threshold).astype(int)
    tn, fp, fn, tp = confusion_matrix(y_true, pred, labels=[0, 1]).ravel()
    recall = tp / (tp + fn) if (tp + fn) else 0.0
    precision = tp / (tp + fp) if (tp + fp) else 0.0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) else 0.0
    return {
        "threshold": round(float(threshold), 4),
        "tn": int(tn), "fp": int(fp), "fn": int(fn), "tp": int(tp),
        "accuracy": round(float((tp + tn) / len(y_true)), 4),
        "recall": round(float(recall), 4),
        "precision": round(float(precision), 4),
        "f1": round(float(f1), 4),
        "false_alarm_rate": round(float(fp / (fp + tn)) if (fp + tn) else 0.0, 4),
    }


def main() -> None:
    results: dict = {}

    X, y = load_secom()
    fail = y["fail"]
    results["dataset"] = {
        "units": int(X.shape[0]),
        "sensors_raw": int(X.shape[1]),
        "fails": int(fail.sum()),
        "passes": int((fail == 0).sum()),
        "fail_rate": round(float(fail.mean()), 4),
        "date_min": str(y["timestamp"].min()),
        "date_max": str(y["timestamp"].max()),
        "overall_missing_pct": round(float(X.isna().mean().mean() * 100), 2),
        "sensors_all_missing_or_constant": int(
            (X.std(skipna=True).fillna(0) == 0).sum()
        ),
    }
    print("Dataset:", json.dumps(results["dataset"], indent=2))

    # ---- split first -------------------------------------------------------
    Xtr_raw, Xte_raw, ytr, yte = train_test_split(
        X, fail, test_size=0.30, stratify=fail, random_state=RANDOM_STATE
    )
    cleaner = fit_cleaner(Xtr_raw)
    Xtr = apply_cleaner(Xtr_raw, cleaner)
    Xte = apply_cleaner(Xte_raw, cleaner)
    results["cleaning"] = {
        "max_missing_threshold": MAX_MISSING,
        "sensors_kept": len(cleaner["keep"]),
        "sensors_dropped": int(X.shape[1] - len(cleaner["keep"])),
        "train_units": int(len(Xtr)), "test_units": int(len(Xte)),
        "train_fails": int(ytr.sum()), "test_fails": int(yte.sum()),
    }
    print("Cleaning:", results["cleaning"])

    # ---- screening (train only) -------------------------------------------
    top, full_screen = screen_features(Xtr, ytr)
    results["screening"] = {
        "top_n_used": TOP_N,
        "n_p_below_005": int((full_screen["p_value"] < 0.05).sum()),
        "n_expected_by_chance": round(0.05 * len(full_screen), 1),
        "n_q_below_010": int((full_screen["q_value"] < 0.10).sum()),
        "top_sensors": top.head(15).round(4).to_dict(orient="records"),
    }
    print(top.head(10).to_string(index=False))
    full_screen.round(6).to_csv(HERE / "feature_screen.csv", index=False)

    feats = list(top["sensor"])
    scaler = StandardScaler().fit(Xtr[feats])
    Xtr_s = scaler.transform(Xtr[feats])
    Xte_s = scaler.transform(Xte[feats])

    # ---- models ------------------------------------------------------------
    logit = LogisticRegression(
        class_weight="balanced", max_iter=5000, random_state=RANDOM_STATE
    ).fit(Xtr_s, ytr)
    rf = RandomForestClassifier(
        n_estimators=500, class_weight="balanced_subsample",
        min_samples_leaf=2, random_state=RANDOM_STATE, n_jobs=-1,
    ).fit(Xtr[feats], ytr)

    proba_lr = logit.predict_proba(Xte_s)[:, 1]
    proba_rf = rf.predict_proba(Xte[feats])[:, 1]

    # baseline: predict "pass" for everything
    results["baseline_always_pass"] = {
        "accuracy": round(float((yte == 0).mean()), 4),
        "recall": 0.0, "precision": 0.0,
    }

    model_block = {}
    for name, proba in [("logistic_regression", proba_lr), ("random_forest", proba_rf)]:
        auc = roc_auc_score(yte, proba)
        ap = average_precision_score(yte, proba)
        block = {
            "roc_auc": round(float(auc), 4),
            "average_precision": round(float(ap), 4),
            "at_threshold_0.5": metrics_at(yte, proba, 0.5),
        }
        # operating point: highest threshold reaching >= 0.60 recall
        prec, rec, thr = precision_recall_curve(yte, proba)
        ok = [(t, r, p) for t, r, p in zip(thr, rec[:-1], prec[:-1]) if r >= 0.60]
        if ok:
            t_sel = max(ok, key=lambda z: z[0])[0]
            block["at_recall_60pct"] = metrics_at(yte, proba, t_sel)
        model_block[name] = block
        print(name, json.dumps(block, indent=2))
    results["models"] = model_block

    # ---- cross-validated sanity check (whole data, CV-internal screening) ---
    cv = StratifiedKFold(5, shuffle=True, random_state=RANDOM_STATE)
    Xall = apply_cleaner(X, fit_cleaner(X))
    cv_proba = cross_val_predict(
        LogisticRegression(class_weight="balanced", max_iter=5000,
                           random_state=RANDOM_STATE),
        StandardScaler().fit_transform(Xall), fail, cv=cv, method="predict_proba",
        n_jobs=-1,
    )[:, 1]
    results["cv_check_all_sensors_logit"] = {
        "roc_auc_5fold": round(float(roc_auc_score(fail, cv_proba)), 4),
        "average_precision_5fold": round(float(average_precision_score(fail, cv_proba)), 4),
        "note": "all 442 sensors, no screening; sanity check that the signal is weak overall",
    }
    print(results["cv_check_all_sensors_logit"])

    # ---- figures -----------------------------------------------------------
    # ROC
    fig, ax = plt.subplots(figsize=(5.5, 5))
    for name, proba in [("Logistic regression", proba_lr), ("Random forest", proba_rf)]:
        fpr, tpr, _ = roc_curve(yte, proba)
        ax.plot(fpr, tpr, lw=1.8, label=f"{name} (AUC={roc_auc_score(yte, proba):.3f})")
    ax.plot([0, 1], [0, 1], "k--", lw=0.8, label="chance")
    ax.set_xlabel("False positive rate"); ax.set_ylabel("True positive rate (recall)")
    ax.set_title("ROC — held-out test set (n=471, 31 fails)")
    ax.legend(fontsize=8); fig.tight_layout()
    fig.savefig(FIG_DIR / "roc_curve.png", dpi=150); plt.close(fig)

    # PR curve
    fig, ax = plt.subplots(figsize=(5.5, 5))
    for name, proba in [("Logistic regression", proba_lr), ("Random forest", proba_rf)]:
        p, r, _ = precision_recall_curve(yte, proba)
        ax.plot(r, p, lw=1.8, label=f"{name} (AP={average_precision_score(yte, proba):.3f})")
    ax.axhline(float(yte.mean()), color="k", ls="--", lw=0.8,
               label=f"base rate = {yte.mean():.3f}")
    ax.set_xlabel("Recall"); ax.set_ylabel("Precision")
    ax.set_title("Precision–recall — held-out test set")
    ax.legend(fontsize=8); fig.tight_layout()
    fig.savefig(FIG_DIR / "pr_curve.png", dpi=150); plt.close(fig)

    # Confusion matrices at the recall-oriented operating point
    fig, axes = plt.subplots(1, 2, figsize=(9, 4))
    for ax, (name, proba) in zip(axes, [("Logistic regression", proba_lr),
                                        ("Random forest", proba_rf)]):
        key = "at_recall_60pct" if "at_recall_60pct" in model_block[
            "logistic_regression" if name.startswith("Logistic") else "random_forest"
        ] else "at_threshold_0.5"
        thr = model_block["logistic_regression" if name.startswith("Logistic")
                          else "random_forest"][key]["threshold"]
        cm = confusion_matrix(yte, (proba >= thr).astype(int), labels=[0, 1])
        ax.imshow(cm, cmap="Blues")
        for i in range(2):
            for j in range(2):
                ax.text(j, i, cm[i, j], ha="center", va="center",
                        color="black", fontsize=13)
        ax.set_xticks([0, 1], ["pred pass", "pred fail"])
        ax.set_yticks([0, 1], ["true pass", "true fail"])
        ax.set_title(f"{name}\nthreshold={thr}", fontsize=10)
    fig.tight_layout(); fig.savefig(FIG_DIR / "confusion_matrices.png", dpi=150)
    plt.close(fig)

    # Class balance
    fig, ax = plt.subplots(figsize=(4.5, 4))
    ax.bar(["pass", "fail"], [int((fail == 0).sum()), int(fail.sum())],
           color=["#4c72b0", "#c44e52"])
    for i, v in enumerate([int((fail == 0).sum()), int(fail.sum())]):
        ax.text(i, v + 15, str(v), ha="center")
    ax.set_ylabel("units"); ax.set_title("SECOM class balance (6.6% fail)")
    fig.tight_layout(); fig.savefig(FIG_DIR / "class_balance.png", dpi=150); plt.close(fig)

    # Top-sensor boxplots
    fig, axes = plt.subplots(2, 3, figsize=(11, 6.5))
    for ax, sensor in zip(axes.ravel(), feats[:6]):
        data = [Xtr.loc[ytr == 0, sensor], Xtr.loc[ytr == 1, sensor]]
        ax.boxplot(data, tick_labels=["pass", "fail"], showfliers=False)
        row = top[top["sensor"] == sensor].iloc[0]
        ax.set_title(f"{sensor}  d={row['cohens_d']:.2f}, p={row['p_value']:.1e}",
                     fontsize=9)
    fig.suptitle("Top screened sensors — distribution by outcome (train split)")
    fig.tight_layout(); fig.savefig(FIG_DIR / "top_sensor_boxplots.png", dpi=150)
    plt.close(fig)

    # Missingness
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.hist(X.isna().mean() * 100, bins=40, color="#4c72b0")
    ax.axvline(40, color="red", ls="--", label="40% drop threshold")
    ax.set_xlabel("% missing per sensor"); ax.set_ylabel("number of sensors")
    ax.set_title("Missingness across 590 sensors"); ax.legend(fontsize=8)
    fig.tight_layout(); fig.savefig(FIG_DIR / "missingness.png", dpi=150); plt.close(fig)

    with open(HERE / "results.json", "w") as f:
        json.dump(results, f, indent=2)
    print("\nWrote results.json and", len(list(FIG_DIR.glob("*.png"))), "figures")
    print(classification_report(yte, (proba_rf >= 0.5).astype(int),
                                target_names=["pass", "fail"], zero_division=0))


if __name__ == "__main__":
    main()
