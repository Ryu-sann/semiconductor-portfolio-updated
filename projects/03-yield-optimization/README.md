# Project 3 — Yield Optimization (Feature Importance)

## Problem statement
If we could adjust only a handful of process parameters, which ones would move yield the most? Rank SECOM's sensors by **importance for predicting failure**, compare multiple ranking methods, and translate the result into recommendations. The business question: *where should engineering effort go first?*

## Data
Same SECOM files (copy into `data/`).

## Suggested analysis steps
1. **EDA & cleaning** — reuse Project 1's pipeline (this is normal and good practice; import it or copy the functions).
2. **Method A: correlation** — point-biserial correlation of each sensor with the fail label.
3. **Method B: statistical tests** — Welch t-test effect sizes (from Project 1).
4. **Method C: model-based importance** — random forest feature importances, and permutation importance on a held-out set (more trustworthy than impurity-based importances).
5. **Compare** — build a table ranking the top 15 sensors under each method. How much do the methods agree? (Rank correlation between lists.)
6. **Sensitivity sketch** — for the top 3 consensus sensors, plot failure rate across binned sensor values (deciles). Is the relationship monotonic, threshold-like, or noisy?
7. **Conclusions** — in `CONCLUSIONS.md`: your prioritized list, confidence in it, and the crucial caveat — **correlation in observational fab data is not causation**; a "recommendation" here means "investigate this parameter," not "turn this knob."

## Files
- `analysis.py` — four ranking methods, agreement analysis, seed-stability check, decile curves
- `RESULTS.md` — verified numbers
- `ranking_comparison.csv`, `consensus_sensors.csv`
- `starter.py` — implements methods A–C and the comparison table
- `CONCLUSIONS.md` — your interpretation, in your own words

## Definition of done
Comparison table + decile plots in `figures/`, `CONCLUSIONS.md` written, pushed to GitHub. Report 2 is based on this project.
