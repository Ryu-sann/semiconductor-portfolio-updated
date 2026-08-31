# Project 2 — Process Variation & Sensor Drift Analysis

## Problem statement
Fab processes drift: tools age, chemistries deplete, chambers foul. Using SECOM's timestamps, analyze **how sensor behavior changes over time** and whether periods of high variation coincide with worse yield. The business question: *which sensors show drift or instability that process engineers should investigate?*

## Data
Same SECOM files as Project 1 (symlink or copy into `data/`).

## Suggested analysis steps
1. **EDA** — production volume and yield over time (weekly resample); pick 10–15 well-populated sensors.
2. **Cleaning** — as in Project 1; keep the timestamp index.
3. **Drift detection** — for each chosen sensor: rolling mean and rolling std (window ≈ 50 units); fit a simple linear trend and record slope; flag sensors whose rolling mean leaves the initial mean ± 2σ band.
4. **Stability / SPC view** — build control charts (individuals chart: value vs. time with center line and ±3σ limits from the first 20% of data). Count out-of-control points per sensor.
5. **Link to yield** — split time into stable vs. unstable periods for the drifting sensors; compare failure rates between periods (chi-squared or proportion z-test).
6. **Conclusions** — in `CONCLUSIONS.md`: which sensors drift, when, and did it plausibly matter for yield? What would you monitor in production?

## Files
- `analysis.py` — weekly yield, drift/trend fits, control charts, excursion-vs-yield tests
- `RESULTS.md` — verified numbers
- `drift_summary.csv`, `stability_vs_yield.csv`, `weekly_yield.csv`
- `starter.py` — loads data, builds rolling statistics and a control-chart helper
- `CONCLUSIONS.md` — your interpretation, in your own words

## Definition of done
Control charts for ≥5 sensors saved to `figures/`, drift summary table, `CONCLUSIONS.md` written, pushed to GitHub.
