"""Project 2 — Process Variation: starter code.

Provides rolling statistics and a control-chart plotting helper.
Drift flagging, yield linkage, and conclusions are yours.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

DATA_DIR = Path(__file__).parent / "data"
FIG_DIR = Path(__file__).parent / "figures"
FIG_DIR.mkdir(exist_ok=True)


def load_secom_timeseries():
    X = pd.read_csv(DATA_DIR / "secom.data", sep=r"\s+", header=None)
    X.columns = [f"sensor_{i}" for i in range(X.shape[1])]
    y = pd.read_csv(DATA_DIR / "secom_labels.data", sep=r"\s+", header=None,
                    names=["label", "timestamp_str"])
    ts = pd.to_datetime(y["timestamp_str"], dayfirst=True)
    X.index = ts
    X["fail"] = (y["label"].values == 1).astype(int)
    return X.sort_index()


def rolling_stats(s: pd.Series, window: int = 50) -> pd.DataFrame:
    return pd.DataFrame({
        "value": s,
        "roll_mean": s.rolling(window, min_periods=window // 2).mean(),
        "roll_std": s.rolling(window, min_periods=window // 2).std(),
    })


def control_chart(s: pd.Series, name: str, baseline_frac: float = 0.2):
    """Individuals control chart: limits from the first baseline_frac of data."""
    s = s.dropna()
    n_base = max(int(len(s) * baseline_frac), 20)
    mu, sigma = s.iloc[:n_base].mean(), s.iloc[:n_base].std()
    ooc = (s < mu - 3 * sigma) | (s > mu + 3 * sigma)

    fig, ax = plt.subplots(figsize=(11, 4))
    ax.plot(s.index, s.values, lw=0.7, label=name)
    ax.axhline(mu, color="green", label="baseline mean")
    for k in (3, -3):
        ax.axhline(mu + k * sigma, color="red", ls="--",
                   label="±3σ" if k == 3 else None)
    ax.scatter(s.index[ooc], s[ooc], color="red", s=14, zorder=3,
               label=f"out of control (n={ooc.sum()})")
    ax.set_title(f"Control chart — {name}")
    ax.set_xlabel("time"); ax.set_ylabel("reading"); ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(FIG_DIR / f"control_{name}.png", dpi=150)
    plt.close(fig)
    return ooc.sum(), mu, sigma


if __name__ == "__main__":
    df = load_secom_timeseries()
    weekly = df["fail"].resample("W").agg(units="count", fails="sum")
    weekly["yield_pct"] = 100 * (1 - weekly["fails"] / weekly["units"])
    print(weekly)
    # --- Your work starts here ---
    # 1. Choose 10-15 low-missingness sensors: df.isna().mean().nsmallest(15)
    # 2. rolling_stats + linear trend slope per sensor (np.polyfit)
    # 3. control_chart() per sensor; summarize out-of-control counts
    # 4. Compare fail rates in stable vs unstable periods; write CONCLUSIONS.md
