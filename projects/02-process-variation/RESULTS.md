# Project 2 — Verified Results

Produced by `analysis.py`; reproducible from `results.json`, `drift_summary.csv`,
`stability_vs_yield.csv`, `weekly_yield.csv`.

## 1. Production run

| Quantity | Value |
|---|---|
| Window | 2008-07-19 → 2008-10-17 (89 days, 14 weeks) |
| Units | 1,567 · Failures 104 |
| Overall yield | 93.36% |
| Weekly yield range | 76.92% (week of 2008-07-20) → 98.94% (final partial week) |

Yield is not flat across the run: the weekly spread is 22 percentage points,
which is exactly the kind of variation a process engineer would want explained.

## 2. Sensors monitored

15 sensors selected by the objective rule *missingness ≤ 5% and non-constant,
lowest missingness first*. All 15 have 0.00% missing values.

## 3. Drift and stability

Baseline = first 313 units (20% of the run); control limits = baseline mean ± 3σ.

| Sensor | Trend (baseline σ per 1000 units) | Pearson r | p | Points beyond 3σ | % |
|---|---|---|---|---|---|
| sensor_88 | −0.119 | −0.054 | 3.4e-02 | 28 | 1.79 |
| sensor_495 | +0.106 | +0.048 | 5.8e-02 | 24 | 1.53 |
| sensor_113 | +0.356 | +0.161 | 1.5e-10 | 20 | 1.28 |
| sensor_86 | +0.212 | +0.096 | 1.4e-04 | 16 | 1.02 |
| sensor_386 | −0.033 | −0.015 | 5.5e-01 | 11 | 0.70 |
| sensor_393 | **−0.741** | **−0.335** | **1.9e-42** | 11 | 0.70 |
| sensor_87 | +0.246 | +0.111 | 9.9e-06 | 6 | 0.38 |
| sensor_493 | −0.207 | −0.094 | 2.0e-04 | 6 | 0.38 |

(Full 15-row table in `drift_summary.csv`.)

Headline numbers:

- **5 of 15 sensors show a linear trend at p < 0.001.** The clearest is
  sensor_393, drifting −0.74 baseline σ per 1,000 units (r = −0.335, p ≈ 2e-42) —
  a steady one-directional decline across the whole quarter.
- Median out-of-control rate is **0.51%**, versus **0.27%** expected if each
  sensor were stable and normally distributed — mildly more excursions than a
  purely stable process would produce.
- Only **1 of 15** sensors (sensor_390) has a 50-unit rolling mean that leaves the
  baseline ±2σ band. Trends are real but slow; nothing runs away.

## 4. Do excursions coincide with failures?

**Unit level** — a unit is flagged if any of the 15 monitored sensors is beyond
3σ for that unit:

| Group | Units | Fails | Fail rate |
|---|---|---|---|
| Flagged (≥1 sensor out of control) | 138 | 12 | 8.70% |
| Not flagged | 1,429 | 92 | 6.44% |

z = 1.017, **p = 0.309 — not significant.** Being flagged by *any* monitored
sensor does not meaningfully predict failure.

**Per sensor** (15 two-proportion tests, Bonferroni α = 0.0033):

| Sensor | OOC units | OOC fails | Fail rate (OOC) | Fail rate (in control) | p |
|---|---|---|---|---|---|
| sensor_114 | 7 | 3 | **42.86%** | 6.47% | **1.1e-04** |
| sensor_493 | 6 | 2 | 33.33% | 6.53% | 8.5e-03 |
| sensor_386 | 11 | 2 | 18.18% | 6.56% | 0.123 |
| sensor_86 | 16 | 0 | 0.00% | 6.71% | 0.284 |

2 of 15 reach p < 0.05 (0.75 expected by chance); **1 survives Bonferroni
correction** — sensor_114, where 3 of 7 out-of-control units failed. Seven units
is a very small sample and the finding should be treated as a hypothesis, not a
result.

## 5. Figures

`weekly_yield.png`, `drift_slopes.png`, and individuals control charts for the
six most excursion-prone sensors (`control_sensor_88.png`, `_495`, `_113`, `_86`,
`_386`, `_393`).
