# Project 1 — Verified Results

All numbers below are produced by `analysis.py` on the UCI SECOM dataset and are
reproducible: place the two data files in `data/`, run `python analysis.py`, and
compare against `results.json`. Nothing here is estimated.

- Run date: 2026-08-23 · random_state = 42 · scikit-learn 1.8.0
- Data checksums (MD5): `secom.data` = e4716cda08f7e67afe99a199eec6a801,
  `secom_labels.data` = ec589b71d8fd35adef98bca758bcc545

## 1. Dataset

| Quantity | Value |
|---|---|
| Units | 1,567 |
| Sensors (raw) | 590 |
| Failures | 104 (6.64%) |
| Passes | 1,463 |
| Production window | 2008-07-19 → 2008-10-17 (89 days) |
| Overall missing cells | 4.54% |
| Sensors constant or fully missing | 116 |

## 2. Cleaning (fit on the training split only)

Sensors with >40% missing values or zero variance were dropped; remaining gaps
were median-imputed. **442 of 590 sensors retained, 148 dropped.**
Stratified 70/30 split: 1,096 train units (73 fails) / 471 test units (31 fails).

> Design note: the median values, the variance filter and the feature screen are
> all fit on the training split and then applied to the test split. Screening on
> the full dataset first leaks test labels into feature selection and inflates
> every metric that follows.

## 3. Univariate screening (Welch t-test, train split)

- 56 of 442 sensors reach p < 0.05. About 22 would be expected by chance alone.
- **17 sensors survive Benjamini–Hochberg FDR control at q < 0.10.**

| Rank | Sensor | \|t\| | p | Cohen's d |
|---|---|---|---|---|
| 1 | sensor_129 | 5.14 | 3e-06 | +0.43 |
| 2 | sensor_103 | 4.76 | 8e-06 | +0.65 |
| 3 | sensor_577 | 4.68 | 8e-06 | −0.25 |
| 4 | sensor_135 | 4.43 | 2e-05 | −0.25 |
| 5 | sensor_408 | 4.36 | 3e-05 | −0.25 |
| 6 | sensor_270 | 3.90 | 2e-04 | −0.28 |
| 7 | sensor_573 | 3.90 | 2e-04 | −0.25 |
| 8 | sensor_59 | 3.81 | 3e-04 | +0.59 |

Full table: `feature_screen.csv`.

## 4. Model performance (held-out test set, n = 471, 31 fails)

Both models use balanced class weights and the top-40 screened sensors.

| Model | ROC-AUC | Average precision | Base rate |
|---|---|---|---|
| Logistic regression | **0.752** | 0.172 | 0.066 |
| Random forest | **0.771** | 0.186 | 0.066 |

### Confusion matrices

Logistic regression at the default 0.50 threshold:

| | pred pass | pred fail |
|---|---|---|
| **true pass** | 340 | 100 |
| **true fail** | 10 | 21 |

Recall 0.677 · Precision 0.174 · F1 0.276 · False-alarm rate 0.227 · Accuracy 0.767

Random forest at threshold 0.095 (tuned for ≈60% recall):

| | pred pass | pred fail |
|---|---|---|
| **true pass** | 338 | 102 |
| **true fail** | 12 | 19 |

Recall 0.613 · Precision 0.157 · F1 0.250 · False-alarm rate 0.232 · Accuracy 0.758

**At its default 0.50 threshold the random forest predicts "pass" for all 471 test
units** — recall 0.000, accuracy 0.934. Balanced class weights alone did not stop
it from collapsing to the majority class; the threshold had to be moved explicitly.

### Reference points

- Always-predict-pass: accuracy 0.934, recall 0.000. Any accuracy figure must be
  compared against this, not against zero.
- 5-fold cross-validated logistic regression on all 442 sensors with *no*
  screening: ROC-AUC 0.657, AP 0.130 — weaker than the screened model, and a
  reminder that most of the 442 sensors are noise.

## 5. Figures

`figures/class_balance.png`, `missingness.png`, `top_sensor_boxplots.png`,
`roc_curve.png`, `pr_curve.png`, `confusion_matrices.png`
