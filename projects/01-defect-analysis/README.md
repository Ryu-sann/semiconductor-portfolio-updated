# Project 1 — Semiconductor Defect Analysis (Pass/Fail Classification)

## Problem statement
A fab produces units monitored by 590 in-line sensors. Some units fail final test. Using the UCI SECOM dataset (1,567 units, real fab sensor data), determine **which sensor signals are most associated with failure** and build a baseline model that classifies defective vs. non-defective units. The business question: *can we flag likely-bad units early from sensor data alone?*

## Data
- `data/secom.data` — 1567 × 590 sensor matrix (space-separated, no header)
- `data/secom_labels.data` — label (−1 = pass, 1 = fail) + timestamp
- Download from: https://archive.ics.uci.edu/dataset/179/secom

## Suggested analysis steps
1. **EDA** — class balance (spoiler: heavily imbalanced, ~6.6% fail), missingness audit, sensor distributions.
2. **Cleaning** — drop >40%-missing and zero-variance columns; median-impute the rest; standardize.
3. **Feature screening** — effect sizes / t-tests per sensor; keep the top 30–50.
4. **Modeling** — start with logistic regression; then try a random forest. Because of class imbalance, use `class_weight="balanced"` and evaluate with precision/recall/F1 and a confusion matrix — accuracy alone is meaningless here (a model predicting "pass" for everything is 93% accurate and useless).
5. **Visualization** — top-feature boxplots by class, ROC curve, confusion matrix heatmap.
6. **Conclusions** — write your own interpretation in `CONCLUSIONS.md`: which sensors matter, how good is the model, what would you tell a process engineer, and what are the limits of this data?

## Files
- `analysis.py` — the full pipeline (split → clean → screen → model → figures)
- `RESULTS.md` — verified numbers, reproducible from `results.json`
- `feature_screen.csv` — all 442 sensors with t, p, Cohen's d, FDR q
- `starter.py` — loads and cleans the data, gets you to step 3
- `CONCLUSIONS.md` — interpretation (this is the part the reports are graded on — write it in your own words)

## Definition of done
Analysis runs end-to-end, figures saved to `figures/`, `CONCLUSIONS.md` written in your own words, pushed to GitHub.
