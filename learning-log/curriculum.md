# Month 1 Curriculum — Python for Semiconductor Data Analysis

Self-paced, ~5–8 hrs/week. Each week ends with the matching exercise set in `exercises/`.
Free resources are listed first; paid options fit the $400 course budget line.

## Week 1 — Python Basics
**Goal:** Write and run Python scripts confidently; understand core data structures.
- Topics: variables & types, lists/dicts/tuples/sets, control flow, functions, list comprehensions, reading files, virtual environments, Jupyter notebooks.
- Resources:
  - *Python for Everybody* (py4e.com, free) — Ch. 1–10
  - Official Python tutorial (docs.python.org) — sections 3–5
  - Paid option: Coursera "Python for Everybody" specialization (audit free; certificate ~$49)
- Exercise set: `exercises/01-python-basics.md`

## Week 2 — Pandas
**Goal:** Load, clean, filter, group, and merge tabular data — the daily bread of yield analysis.
- Topics: DataFrame/Series, indexing (`loc`/`iloc`), missing data (`isna`, `fillna`, `dropna`), `groupby`/aggregation, merging/joining, datetime handling, reading CSV/Excel.
- Resources:
  - *Pandas Getting Started* tutorials (pandas.pydata.org, free)
  - Kaggle "Pandas" micro-course (free, ~4 hrs)
  - Paid option: DataCamp "Data Manipulation with pandas" (~$25/mo)
- Exercise set: `exercises/02-pandas.md`

## Week 3 — NumPy & Statistics
**Goal:** Vectorized computation and the statistics used in process control.
- Topics: arrays, broadcasting, vectorized math, random sampling; mean/median/std, percentiles, correlation, z-scores, normal distribution, control limits (±3σ), basic hypothesis testing with `scipy.stats`.
- Resources:
  - *NumPy Quickstart* (numpy.org, free)
  - Khan Academy statistics units (free) for the conceptual side
  - scipy.stats documentation examples
- Exercise set: `exercises/03-numpy.md`

## Week 4 — Visualization (matplotlib / seaborn / plotly)
**Goal:** Produce clear, labeled figures that could go in a report.
- Topics: line/scatter/bar/histogram, subplots, styling & labeling, seaborn statistical plots (boxplot, heatmap, pairplot), interactive plotly charts, saving figures for reports.
- Resources:
  - matplotlib tutorials (matplotlib.org, free)
  - seaborn tutorial gallery (free)
  - Plotly Express docs (free)
- Exercise set: `exercises/04-visualization.md`

## Primary dataset for the whole month
**UCI SECOM** — real semiconductor manufacturing data: 1,567 production runs × 590 sensor signals, with pass/fail yield labels.
- Download: https://archive.ics.uci.edu/dataset/179/secom (files: `secom.data`, `secom_labels.data`)
- Save both files into `learning-log/data/` and `projects/*/data/` as needed.

## Exit criteria for Month 1
Complete all four exercise sets, then answer the 5 questions in `self-check.md` without looking things up. If two or more feel shaky, spend 2–3 extra days on those topics before starting the projects.
