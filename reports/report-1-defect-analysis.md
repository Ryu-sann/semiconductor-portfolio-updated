# Formal Analysis Report 1 — Defect Analysis of Semiconductor Manufacturing Data

**Author:** Ryunosuke Tago · **Date:** ____ · **Project:** `projects/01-defect-analysis/`

> **Draft with verified numbers.** Every figure quoted below is reproduced by
> `projects/01-defect-analysis/analysis.py` and recorded in `RESULTS.md` /
> `results.json`. The wording of the interpretation and recommendations is a
> draft — rewrite it in your own voice before submitting.

## 1. Objective
Identify which of 590 in-line sensor signals are most associated with unit failure
in a real semiconductor production line (UCI SECOM dataset, 1,567 units, July–October
2008), and evaluate whether failures can be predicted from sensor data alone.

## 2. Methodology
Data were split 70/30 with stratification **before** any cleaning, so that
imputation medians, the variance filter and the feature screen were all fit on the
training split alone; screening on the full dataset first would leak test labels
into feature selection. Sensors with >40% missing values or zero variance were
dropped, leaving **442 of 590**; remaining gaps were median-imputed. Because only
**6.64%** of units fail (104 of 1,567), class imbalance was handled with balanced
class weights and evaluated with precision, recall, F1, ROC-AUC and average
precision rather than accuracy. Sensors were screened with Welch t-tests and
Benjamini–Hochberg FDR control; a logistic regression baseline and a random forest
were trained on the top 40 screened sensors and evaluated on the 471 held-out
units (31 failures).

## 3. Findings
- **Screening.** 56 of 442 sensors reach p < 0.05 against ~22 expected by chance;
  **17 survive FDR control at q < 0.10**. Top discriminators: sensor_129 (|t| = 5.14),
  sensor_103 (4.76, Cohen's d = 0.65), sensor_577 (4.68), sensor_135 (4.43),
  sensor_59 (3.81, d = 0.59).
- **Models.** Random forest ROC-AUC **0.771** (AP 0.186); logistic regression
  ROC-AUC **0.752** (AP 0.172). Base failure rate 0.066.
- **Operating point.** At a threshold catching ~two-thirds of failures, logistic
  regression finds 21 of 31 true failures but flags 100 of 440 good units:
  recall 0.68, precision 0.17, false-alarm rate 0.23. Operationally that is about
  five investigations per real defect caught, against roughly fifteen if units were
  sampled at random — a ~3× enrichment over the base rate, useful for triage and
  far short of disposition.
- **A cautionary result.** At its default 0.50 threshold the random forest predicted
  "pass" for all 471 test units: 93.4% accuracy, zero defects caught. Balanced class
  weights did not prevent the collapse; the threshold had to be moved to 0.095
  explicitly. The always-predict-pass baseline scores the same 93.4%.
- **Sanity check.** 5-fold CV logistic regression on all 442 sensors without
  screening: ROC-AUC 0.657 — most sensors are noise.
- Figures: `projects/01-defect-analysis/figures/`.

## 4. Recommendations
1. **Use this as a triage signal, not a disposition rule.** At precision 0.17 the
   model is wrong five times in six when it flags a unit; its value is in ordering
   which units get inspected first under limited inspection capacity.
2. **Set the threshold from cost, not from a recall target.** The right operating
   point follows from the ratio of the cost of a missed defect to the cost of an
   unnecessary inspection — a number the fab has and this dataset does not.
3. **Treat the instrumentation itself as a finding.** 116 of 590 sensors are
   constant or entirely missing and 148 were dropped outright. A quarter of the
   monitored channels contributed nothing.

## 5. Limitations
Sensor names are anonymized, so no physical interpretation is possible without the
fab's own mapping; the data are observational, so associations are not causal and a
predictive sensor may be measuring a symptom rather than a cause; **all test-set
metrics rest on 31 failures**, giving wide uncertainty on recall; many SECOM sensors
are mutually correlated, so which member of a group ranks highest is close to
arbitrary; and the data describe one line over one quarter in 2008.
