# Semiconductor Data Analysis Portfolio

Career exploration portfolio — physics student at SUNY Geneseo building toward
semiconductor yield/process data analysis. Three analyses of **real fab sensor
data** (UCI SECOM: 1,567 units, 590 in-line sensors, July–October 2008).

## Headline results

| Project | Question | Verified result |
|---|---|---|
| [1 — Defect detection](projects/01-defect-analysis/) | Can failures be predicted from sensor data alone? | ROC-AUC **0.771**; at ~65% recall, precision **0.17** — a triage signal, not a disposition tool. At its default threshold the random forest scored 93.4% accuracy by catching **zero** defects. |
| [2 — Process variation](projects/02-process-variation/) | Which sensors drift, and does it cost yield? | **5 of 15** monitored sensors trend at p < 0.001 (sensor_393: −0.74σ per 1,000 units). Excursions did **not** significantly predict failure (8.70% vs 6.44%, p = 0.31). |
| [3 — Yield drivers](projects/03-yield-optimization/) | Which parameters should engineering investigate first? | Four ranking methods name **43 distinct** sensors in their top-15 lists; only **sensor_59 and sensor_103** survive all four. Failure rate spans 1.9% → 16.6% across sensor_59's deciles. |

Each project directory contains `RESULTS.md` (verified numbers, reproducible),
`CONCLUSIONS.md` (interpretation), `analysis.py` (the full pipeline) and `figures/`.

## Layout
- `projects/` — the three analyses: defect classification, process variation/drift, yield-driver ranking
- `reports/` — two formal analysis reports + a US/Japan/China industry trends comparison
- `research/` — [public-source stakeholder research](research/stakeholder-research.md) on six semiconductor roles (yield engineer, process engineer, data/ML engineer, equipment engineer, researcher, industry analyst), each connected back to a specific project result, with interview-prep questions for each
- `learning-log/` — curriculum, exercises, outreach templates
- `progress.md` — deliverable tracker · `budget.md` — award budget

**A note on `research/stakeholder-research.md`:** it is explicitly *not* a
record of interviews conducted — no one was contacted. It's a synthesis of
job postings, technical papers, and one industry workforce report, each
claim linked to its source, used to sharpen the questions for the real
informational interviews Month 3 still requires.

## Reproducing the analyses
The raw data is not committed (see `.gitignore`). Download it once and copy into
each project's `data/` folder:

```bash
# https://archive.ics.uci.edu/dataset/179/secom  ->  secom.data, secom_labels.data
pip install pandas numpy scipy scikit-learn matplotlib
cd projects/01-defect-analysis && python analysis.py   # writes results.json + figures/
```
Expected MD5 checksums are in each `data/README.txt`. All scripts fix
`random_state = 42`; re-running should reproduce every number in `RESULTS.md`.

## Method notes worth knowing about
- Train/test splitting happens **before** imputation and feature screening, so the
  reported metrics are not inflated by leakage.
- Accuracy is never used as a headline metric — the always-predict-pass baseline is
  93.4%.
- Univariate screening is FDR-controlled (Benjamini–Hochberg), and feature rankings
  are checked across four methods and five random seeds rather than reported from one run.

## To publish this repo
```
git remote add origin https://github.com/<your-username>/semiconductor-portfolio.git
git branch -M main && git push -u origin main
```
