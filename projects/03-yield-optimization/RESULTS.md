# Project 3 — Verified Results

Produced by `analysis.py`; see `results.json`, `ranking_comparison.csv`,
`consensus_sensors.csv`.

Setup: 442 sensors after cleaning, 1,567 units, 104 failures (6.64%).
Random forest test ROC-AUC **0.774** (stratified 70/30 split, seed 42).

## 1. Four ranking methods

| | Method | Basis |
|---|---|---|
| A | Point-biserial correlation | linear association with the fail label |
| B | Welch t-test \|t\| | class-mean separation |
| C | Random-forest impurity importance | in-model split gain (biased toward high-cardinality features) |
| D | Permutation importance | mean drop in **held-out ROC-AUC** when the sensor is shuffled |

## 2. The methods largely disagree

Spearman ρ across all 442 sensors:

| Pair | ρ |
|---|---|
| correlation ↔ t-test | **0.881** |
| t-test ↔ RF impurity | 0.348 |
| correlation ↔ RF impurity | 0.313 |
| RF impurity ↔ permutation | 0.078 |
| t-test ↔ permutation | 0.050 |
| correlation ↔ permutation | **−0.002** |

Top-15 set overlap (out of 15): t-test ∩ RF 6 · correlation ∩ t-test 5 ·
correlation ∩ RF 5 · RF ∩ permutation 4 · t-test ∩ permutation 3 ·
correlation ∩ permutation 2.

The four top-15 lists contain **43 distinct sensors**. If the methods agreed
perfectly there would be 15.

## 3. Consensus

| Sensor | Methods ranking it top-15 | corr | t-test | RF | perm |
|---|---|---|---|---|---|
| **sensor_59** | 4 / 4 | 1 | 2 | 1 | 1 |
| **sensor_103** | 4 / 4 | 2 | 3 | 2 | 2 |
| sensor_510 | 3 / 4 | 3 | 15 | 9 | 314 |
| sensor_129 | 3 / 4 | 13 | 1 | 4 | 85 |

Only **sensor_59 and sensor_103** are selected by all four methods, and they are
top-3 under every one of them. sensor_510 and sensor_129 look like consensus
picks on a three-of-four count but rank 314th and 85th under permutation
importance — the one method scored on held-out data.

## 4. Ranking stability across random seeds

The forest was refit with 5 different train/test splits and seeds:

- Mean top-15 overlap between any two seeds: **7.3 of 15** (range 5–9).
- Sensors in the top 15 under **all five** seeds: sensor_59, sensor_103,
  sensor_130, sensor_205.

Roughly half of a single random-forest top-15 list is an artifact of the split.

## 5. Decile failure rates

Failure rate by decile of sensor value, all 1,567 units, base rate 6.64%:

| Sensor | Lowest decile | Highest decile | Max/min | Monotonic trend (Spearman) |
|---|---|---|---|---|
| sensor_59 | 1.91% | **16.56%** | 8.7× | ρ = 0.681, p = 0.030 |
| sensor_103 | 1.92% | **14.47%** | 7.5× | ρ = 0.681, p = 0.030 |
| sensor_510 | 1.91% | **15.29%** | 8.0× | ρ = 0.685, p = 0.029 |

sensor_59 by decile: 5.1 · 3.2 · 1.9 · 1.9 · 3.1 · 7.2 · 4.5 · 6.4 · 16.6 · 16.6

The relationship is not a clean straight line — it is flat-to-noisy through the
first eight deciles and then roughly triples in the top two. That is a
**threshold-like** pattern, not a proportional one.

## 6. Figures

`rank_agreement.png`, `consensus.png`, `permutation_importance.png`,
`decile_failure_rates.png`
