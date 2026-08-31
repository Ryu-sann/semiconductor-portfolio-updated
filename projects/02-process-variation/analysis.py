"""Project 2 - Process Variation & Sensor Drift: full analysis.

Question: which sensors drift or destabilise over the 3-month SECOM run, and
do unstable periods coincide with worse yield?

Method:
  1. weekly production volume + yield
  2. pick the 15 lowest-missingness, non-constant sensors
  3. per sensor: OLS trend slope (normalised), rolling mean/std (window 50),
     drift flag = rolling mean leaves baseline mean +/- 2 sigma
  4. individuals control chart, baseline = first 20% of the run, +/-3 sigma
  5. for the most out-of-control sensors: split units into in-control vs
     out-of-control periods and compare fail rates (two-proportion z-test)

Outputs: figures/*.png, drift_summary.csv, results.json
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

HERE = Path(__file__).parent
DATA_DIR = HERE / "data"
FIG_DIR = HERE / "figures"
FIG_DIR.mkdir(exist_ok=True)

WINDOW = 50
N_SENSORS = 15
BASELINE_FRAC = 0.20


def load_secom_timeseries() -> pd.DataFrame:
    X = pd.read_csv(DATA_DIR / "secom.data", sep=r"\s+", header=None)
    X.columns = [f"sensor_{i}" for i in range(X.shape[1])]
    y = pd.read_csv(
        DATA_DIR / "secom_labels.data", sep=r"\s+", header=None,
        names=["label", "timestamp_str"],
    )
    X.index = pd.to_datetime(y["timestamp_str"], dayfirst=True)
    X.index.name = "timestamp"
    X["fail"] = (y["label"].values == 1).astype(int)
    return X.sort_index()


def two_proportion_z(k1, n1, k2, n2) -> tuple[float, float]:
    if n1 == 0 or n2 == 0:
        return float("nan"), float("nan")
    p1, p2 = k1 / n1, k2 / n2
    p = (k1 + k2) / (n1 + n2)
    se = np.sqrt(p * (1 - p) * (1 / n1 + 1 / n2))
    if se == 0:
        return float("nan"), float("nan")
    z = (p1 - p2) / se
    return float(z), float(2 * (1 - stats.norm.cdf(abs(z))))


def main() -> None:
    results: dict = {}
    df = load_secom_timeseries()
    fail = df["fail"]
    sensors_all = [c for c in df.columns if c != "fail"]

    # ---- weekly yield ------------------------------------------------------
    weekly = fail.resample("W").agg(units="count", fails="sum")
    weekly = weekly[weekly["units"] > 0]
    weekly["yield_pct"] = 100 * (1 - weekly["fails"] / weekly["units"])
    weekly.round(3).to_csv(HERE / "weekly_yield.csv")
    results["run_window"] = {
        "start": str(df.index.min()), "end": str(df.index.max()),
        "days": int((df.index.max() - df.index.min()).days),
        "units": int(len(df)), "fails": int(fail.sum()),
        "overall_yield_pct": round(float(100 * (1 - fail.mean())), 2),
        "weeks": int(len(weekly)),
        "weekly_yield_min_pct": round(float(weekly["yield_pct"].min()), 2),
        "weekly_yield_max_pct": round(float(weekly["yield_pct"].max()), 2),
        "worst_week": str(weekly["yield_pct"].idxmin().date()),
        "best_week": str(weekly["yield_pct"].idxmax().date()),
    }
    print(json.dumps(results["run_window"], indent=2))

    fig, axes = plt.subplots(2, 1, figsize=(10, 6), sharex=True)
    axes[0].bar(weekly.index, weekly["units"], width=5, color="#4c72b0")
    axes[0].set_ylabel("units started"); axes[0].set_title("Weekly volume and yield")
    axes[1].plot(weekly.index, weekly["yield_pct"], "o-", color="#c44e52")
    axes[1].axhline(100 * (1 - fail.mean()), ls="--", color="grey",
                    label=f"run average {100*(1-fail.mean()):.1f}%")
    axes[1].set_ylabel("yield %"); axes[1].legend(fontsize=8)
    fig.tight_layout(); fig.savefig(FIG_DIR / "weekly_yield.png", dpi=150); plt.close(fig)

    # ---- sensor selection --------------------------------------------------
    miss = df[sensors_all].isna().mean()
    var_ok = df[sensors_all].std(skipna=True) > 0
    candidates = miss[(miss <= 0.05) & var_ok].sort_values().index
    chosen = list(candidates[:N_SENSORS])
    results["sensor_selection"] = {
        "criteria": "missingness <= 5% and non-constant, lowest missingness first",
        "n_candidates": int(len(candidates)),
        "chosen": chosen,
    }

    # ---- drift + SPC per sensor -------------------------------------------
    rows = []
    n_base = max(int(len(df) * BASELINE_FRAC), 20)
    for s in chosen:
        v = df[s].astype(float)
        v_f = v.ffill().bfill()
        x = np.arange(len(v_f))
        slope, intercept = np.polyfit(x, v_f.values, 1)
        sd = v_f.std()
        slope_per_1000 = slope * 1000
        slope_sigma_per_1000 = slope_per_1000 / sd if sd > 0 else 0.0
        r, p_trend = stats.pearsonr(x, v_f.values)

        base = v_f.iloc[:n_base]
        mu, sigma = base.mean(), base.std()
        roll = v_f.rolling(WINDOW, min_periods=WINDOW // 2).mean()
        drift_flag = bool(((roll < mu - 2 * sigma) | (roll > mu + 2 * sigma)).any())
        ooc = (v_f < mu - 3 * sigma) | (v_f > mu + 3 * sigma)

        rows.append({
            "sensor": s,
            "missing_pct": round(float(miss[s] * 100), 2),
            "baseline_mean": round(float(mu), 4),
            "baseline_sigma": round(float(sigma), 4),
            "slope_sigma_per_1000_units": round(float(slope_sigma_per_1000), 3),
            "trend_r": round(float(r), 3),
            "trend_p": float(f"{p_trend:.3g}"),
            "rolling_mean_exits_2sigma": drift_flag,
            "ooc_points_3sigma": int(ooc.sum()),
            "ooc_pct": round(float(100 * ooc.mean()), 2),
        })

    drift = pd.DataFrame(rows).sort_values("ooc_points_3sigma", ascending=False)
    drift.to_csv(HERE / "drift_summary.csv", index=False)
    print(drift.to_string(index=False))
    results["drift_summary"] = drift.to_dict(orient="records")
    results["drift_headline"] = {
        "sensors_examined": len(chosen),
        "n_with_rolling_mean_outside_2sigma": int(drift["rolling_mean_exits_2sigma"].sum()),
        "n_with_significant_linear_trend_p001": int((drift["trend_p"] < 0.001).sum()),
        "median_ooc_pct": round(float(drift["ooc_pct"].median()), 2),
        "expected_ooc_pct_if_stable_normal": 0.27,
    }
    print(results["drift_headline"])

    # ---- control charts for the 6 most out-of-control ----------------------
    top6 = list(drift["sensor"].head(6))
    for s in top6:
        v = df[s].astype(float).ffill().bfill()
        base = v.iloc[:n_base]
        mu, sigma = base.mean(), base.std()
        ooc = (v < mu - 3 * sigma) | (v > mu + 3 * sigma)
        fig, ax = plt.subplots(figsize=(11, 3.6))
        ax.plot(v.index, v.values, lw=0.6, color="#4c72b0")
        ax.plot(v.index, v.rolling(WINDOW, min_periods=25).mean(), lw=1.6,
                color="orange", label=f"rolling mean (w={WINDOW})")
        ax.axhline(mu, color="green", lw=1, label="baseline mean")
        ax.axhline(mu + 3 * sigma, color="red", ls="--", lw=0.9, label="±3σ")
        ax.axhline(mu - 3 * sigma, color="red", ls="--", lw=0.9)
        ax.scatter(v.index[ooc], v[ooc], color="red", s=12, zorder=3,
                   label=f"out of control (n={int(ooc.sum())})")
        ax.set_title(f"Individuals control chart — {s} "
                     f"(baseline = first {n_base} units)", fontsize=10)
        ax.legend(fontsize=7, ncol=4)
        fig.tight_layout(); fig.savefig(FIG_DIR / f"control_{s}.png", dpi=150)
        plt.close(fig)

    # ---- SPC excursions vs yield ------------------------------------------
    # Per-unit excursion count across the 15 monitored sensors, then two views:
    #   (a) unit level: units flagged by >=1 sensor vs units flagged by none
    #   (b) per sensor: fail rate on that sensor's out-of-control units
    ooc_matrix = pd.DataFrame(index=df.index)
    for s in chosen:
        v = df[s].astype(float).ffill().bfill()
        base = v.iloc[:n_base]
        mu, sigma = base.mean(), base.std()
        ooc_matrix[s] = ((v < mu - 3 * sigma) | (v > mu + 3 * sigma)).astype(int)

    n_flags = ooc_matrix.sum(axis=1)
    flagged = n_flags >= 1
    z_u, p_u = two_proportion_z(int(fail[flagged].sum()), int(flagged.sum()),
                                int(fail[~flagged].sum()), int((~flagged).sum()))
    results["excursion_vs_yield_unit_level"] = {
        "definition": "unit flagged if >=1 of the 15 monitored sensors is beyond 3σ "
                      "of its baseline (first 313 units)",
        "units_flagged": int(flagged.sum()),
        "fails_flagged": int(fail[flagged].sum()),
        "fail_rate_flagged_pct": round(float(100 * fail[flagged].mean()), 2),
        "units_not_flagged": int((~flagged).sum()),
        "fails_not_flagged": int(fail[~flagged].sum()),
        "fail_rate_not_flagged_pct": round(float(100 * fail[~flagged].mean()), 2),
        "z": round(z_u, 3), "p_value": float(f"{p_u:.3g}"),
    }
    print(json.dumps(results["excursion_vs_yield_unit_level"], indent=2))

    link_rows = []
    for s in chosen:
        m = ooc_matrix[s].astype(bool).values
        n_u, n_s = int(m.sum()), int((~m).sum())
        k_u, k_s = int(fail[m].sum()), int(fail[~m].sum())
        z, p = two_proportion_z(k_u, n_u, k_s, n_s)
        link_rows.append({
            "sensor": s,
            "ooc_units": n_u, "ooc_fails": k_u,
            "fail_rate_ooc_pct": round(100 * k_u / n_u, 2) if n_u else None,
            "in_control_units": n_s, "in_control_fails": k_s,
            "fail_rate_in_control_pct": round(100 * k_s / n_s, 2) if n_s else None,
            "z": None if np.isnan(z) else round(z, 3),
            "p_value": None if np.isnan(p) else float(f"{p:.3g}"),
        })
    link = pd.DataFrame(link_rows).sort_values("p_value", na_position="last")
    link.to_csv(HERE / "stability_vs_yield.csv", index=False)
    print(link.to_string(index=False))
    results["stability_vs_yield"] = link.to_dict(orient="records")
    sig = [r for r in link_rows if r["p_value"] is not None and r["p_value"] < 0.05]
    bonf = 0.05 / max(len(link_rows), 1)
    results["stability_vs_yield_headline"] = {
        "sensors_tested": len(link_rows),
        "n_significant_p005_uncorrected": len(sig),
        "expected_by_chance_at_005": round(0.05 * len(link_rows), 2),
        "bonferroni_alpha": round(bonf, 4),
        "n_significant_after_bonferroni": sum(1 for r in sig if r["p_value"] < bonf),
        "caveat": "out-of-control unit counts are small (4-28), so these "
                  "proportion tests are low-powered",
    }
    print(results["stability_vs_yield_headline"])

    # ---- drift overview figure --------------------------------------------
    fig, ax = plt.subplots(figsize=(8, 5))
    d = drift.sort_values("slope_sigma_per_1000_units")
    ax.barh(d["sensor"], d["slope_sigma_per_1000_units"], color="#4c72b0")
    ax.axvline(0, color="k", lw=0.8)
    ax.set_xlabel("linear trend (baseline σ per 1000 units)")
    ax.set_title("Sensor drift magnitude over the 3-month run")
    fig.tight_layout(); fig.savefig(FIG_DIR / "drift_slopes.png", dpi=150); plt.close(fig)

    with open(HERE / "results.json", "w") as f:
        json.dump(results, f, indent=2)
    print("\nWrote results.json,", len(list(FIG_DIR.glob("*.png"))), "figures")


if __name__ == "__main__":
    main()
