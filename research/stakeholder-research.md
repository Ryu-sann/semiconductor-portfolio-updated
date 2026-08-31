# Semiconductor Manufacturing — Stakeholder Perspective Research

## What this is (and isn't)

This is **not** a record of interviews conducted. No one listed here was
contacted. This document synthesizes what people in these six roles say about
their own work in **public sources** — job postings, technical articles,
industry publications, conference/journal papers, and one industry workforce
report — and connects it to the three verified analyses in `projects/`.

Every claim below is attributed to a specific public source with a link.
Where a source is a job posting, that tells you what a company says the role
does, not what any individual says about their experience of it — a real
limitation, noted throughout and in Section 8.

Compiled August 2026. Sources searched via web search; all links live at time
of writing.

---

## 1. Yield Engineer

### What the job actually involves

Micron's yield engineering postings describe the role as identifying and
resolving yield-limiting issues by analyzing inline, parametric, probe and
DOE (design-of-experiment) data, then working with process, equipment and
integration teams to drive defect reduction and technology ramp for
next-generation products [Micron, Yield Enhancement Engineer](https://careers.micron.com/careers/job/40408608).
A related Micron posting for yield *analysis* work adds data mining,
correlation studies against new issues, and root-cause requests to failure
analysis when an inline signal predicts a downstream yield problem
[Micron, NTI Yield Analysis Engineer](https://careers.micron.com/careers/job/41385860).
Newer postings increasingly fold data-analytics tooling directly into the
yield role — scripting, dashboards, and "developing machine learning
solutions" alongside Micron's internal Yield Management Systems
[Micron, Yield Analysis Solution Engineer via Salary.com](https://www.salary.com/job/micron-technology/yield-analysis-solution-engineer/j202410100337368038171).

### Common analytical problems

- Sifting SPC and inline sensor data for signals that correlate with a new
  yield excursion, then separating cause from downstream symptom.
- Pareto-ranking yield and quality limiters by product so engineering effort
  goes to the biggest detractor first [Micron, Process Integration & Yield Enhancement Engineer](https://careers.micron.com/careers/job/39969501).
- Communicating process/tool-related yield sensitivities to the process
  owners who can actually change something, which means translating a
  statistical result into an actionable, specific recommendation.

### Portfolio connection

| Practice from sources | This portfolio |
|---|---|
| Analyze inline sensor data for signals associated with failure | Project 1: 56 of 442 sensors reach p<0.05 in training-split screening; 17 survive FDR control |
| Prioritize which parameters to investigate (Pareto-style ranking) | Project 3: four independent ranking methods narrow 442 sensors to a 2-sensor confirmed consensus (sensor_59, sensor_103) |
| Distinguish a correlated signal from an actionable one | Project 3's caveat — correlation ≠ causation — matches the "candidates for investigation, not causes" framing every source stresses |

### Questions for future informational interviews

1. When an inline sensor correlates with a downstream yield excursion, what's
   the actual workflow to confirm it's not just correlated with something
   else upstream?
2. How do you decide a signal is "actionable" versus "interesting but not
   worth chasing" — is there a formal cost/benefit step, or is it judgment?
3. How much of your day is the statistics versus getting a process owner to
   actually act on a finding?
4. My Project 3 found that four ranking methods (correlation, t-test, RF
   impurity, permutation importance) agree on only 2 of 15 sensors — does
   that match your experience of how noisy real yield-driver rankings are?
5. What does "Pareto of yield limiters" look like in practice — is it
   revisited weekly, per lot, per excursion?

### Sources
- [Micron — Yield Enhancement Engineer](https://careers.micron.com/careers/job/40408608)
- [Micron — NTI Yield Analysis Engineer/Snr Engineer](https://careers.micron.com/careers/job/41385860)
- [Micron — Yield Analysis Solution Engineer (Salary.com)](https://www.salary.com/job/micron-technology/yield-analysis-solution-engineer/j202410100337368038171)
- [Micron — Process Integration & Yield Enhancement Engineer](https://careers.micron.com/careers/job/39969501)

---

## 2. Process Engineer

### What the job actually involves

Postings converge on a consistent core: develop, optimize and maintain
process recipes; hold statistical process control (SPC); run designed
experiments (DOE); and translate process data into control decisions
[VelvetJobs, Semiconductor Process Engineer](https://www.velvetjobs.com/job-descriptions/semiconductor-process-engineer).
A Singapore fab posting is unusually concrete about the actual software
stack: SPC review in tools like SPACE, split-lot/DOE/sort-yield analysis in
JMP and Klarity ACE, SPC chart and lot-database management via PROMIS
(Si-View), and recipe upload/compliance through an RMS
[BeBee, Process Engineer (Reputable Semiconductor company)](https://bebee.com/sg/jobs/process-engineer-reputable-semiconductor-company-adecco-personnel-pte-ltd-perm-central-region--bs-sg-92a5dbd1-a200-456e-b196-d0aeb4e2bf96).
The same posting expects fluency with Cp/Cpk process-capability indices and
ESPC (enhanced/electronic SPC) chart review — the quantitative vocabulary of
"is this process still in control."

### Common analytical problems

- Interpreting out-of-control SPC points: real excursion vs. noise vs.
  measurement artifact.
- Reducing defectivity and improving throughput using "statistical process
  control, DOE techniques, data driven decision making" as one combined
  toolkit, not separate disciplines [VelvetJobs](https://www.velvetjobs.com/job-descriptions/semiconductor-process-engineer).
- Knowing Cp/Cpk well enough to argue whether a process is capable, not just
  whether it's currently in control — a subtly different question.

### Portfolio connection

| Practice from sources | This portfolio |
|---|---|
| SPC individuals/control charts, ±3σ limits | Project 2's control charts, same convention (baseline first 20% of run, ±3σ) |
| Distinguish a genuine excursion from noise | Project 2 found only 1 of 15 sensors' rolling means left a ±2σ band — most "drift" was statistically real but operationally quiet |
| DOE as the standard route from correlation to causation | Both Project 2 and 3's "what I'd do next" sections name a DOE as the necessary next step — this isn't an assumption, it's what every process-engineer source treats as the default confirmatory tool |

### Questions for future informational interviews

1. When an SPC chart flags an out-of-control point, what's the real first
   move — pull the wafer, check the chamber log, or wait for the next point?
2. How do Cp/Cpk expectations differ between a mature node and a ramping one?
3. My Project 2 found sensor drift (up to 0.74σ per 1,000 units) that did
   *not* show a statistically significant link to failure rate — does a
   drifting-but-not-yet-failing signal usually get acted on, or does it wait?
4. How often does a DOE actually get approved after a correlational finding,
   versus the finding just getting logged and monitored?
5. What's the split between recipe-parameter work and cross-functional
   firefighting in a typical week?

### Sources
- [VelvetJobs — Semiconductor Process Engineer](https://www.velvetjobs.com/job-descriptions/semiconductor-process-engineer)
- [BeBee — Process Engineer, semiconductor foundry](https://bebee.com/sg/jobs/process-engineer-reputable-semiconductor-company-adecco-personnel-pte-ltd-perm-central-region--bs-sg-92a5dbd1-a200-456e-b196-d0aeb4e2bf96)
- [Glassdoor — Semiconductor process engineer jobs](https://www.glassdoor.com/Job/semiconductor-process-engineer-jobs-SRCH_KO0,30.htm)
- [O*NET — Semiconductor Processing Technicians](https://www.onetonline.org/link/summary/51-9141.00)

---

## 3. Semiconductor Data / ML Engineer

### What the job actually involves

This role increasingly sits inside manufacturing rather than beside it.
Synopsys's ML engineering posting for defect management describes designing
models for automated wafer/mask defect detection integrated directly into
process workflows [Synopsys](https://careers.synopsys.com/job/bengaluru/machine-learning-engineer-semiconductor-manufacturing/44408/83872176752).
A UTEP faculty posting for AI-in-semiconductor-manufacturing research lists,
almost as a checklist, the exact problem areas the field organizes itself
around: yield and defect causal analysis, predictive maintenance and
remaining-useful-life estimation, virtual metrology, digital twins, and
"uncertainty calibration & trustworthy AI" [UTEP, via Indeed](https://www.indeed.com/q-Data-Science-Semiconductor-jobs.html).

### Common analytical problems

**Class imbalance is the dominant, recurring theme** across the technical
literature specifically written about this domain, not a footnote. Multiple
independent papers using the exact SECOM dataset in this portfolio describe
its ~1:14 fail-to-pass ratio as "severe class imbalance" requiring dedicated
handling — SMOTE/ADASYN oversampling, class-weighted loss, or F-score
metrics instead of accuracy [arXiv, Rare Class Prediction Model for Smart Industry](https://arxiv.org/html/2406.04533); [Electronics journal, Alleviating Class-Imbalance Data of Semiconductor Equipment Anomaly Detection](https://doi.org/10.3390/electronics12030585).

**A methodological caution worth flagging directly:** a Springer chapter
using this same SECOM dataset reports 99.68% accuracy after SMOTE
oversampling and PCA feature reduction [Springer, Fault Detection in Semiconductor Manufacturing Using Advanced ML with Interpretability](https://link.springer.com/chapter/10.1007/978-3-031-83796-8_8).
That is a useful contrast to this portfolio's numbers, not a benchmark to
chase: 99.68% accuracy on a dataset that is 93.4% passing units by default
is the kind of number Project 1's `RESULTS.md` explicitly warns about —
accuracy alone tells you almost nothing on an imbalanced label, and a very
high accuracy figure deserves the same scrutiny as a low one, especially if
resampling happened before rather than after the train/test split.

**Virtual metrology** is the field's other major theme: predicting a
physical measurement (film thickness, critical dimension, overlay) from
process sensor data instead of performing the costly physical measurement
[Nature Index topic page, Virtual Metrology for Semiconductor Manufacturing Processes](https://www.nature.com/nature-index/topics/l4/virtual-metrology-for-semiconductor-manufacturing-processes).
It is conceptually the same move as this portfolio's Project 1 — predict an
outcome from sensor data instead of measuring it directly — applied to a
continuous target instead of a pass/fail label.

### Portfolio connection

| Practice from sources | This portfolio |
|---|---|
| Class imbalance is the central challenge on this exact dataset | Project 1 explicitly reports the always-pass baseline (93.4% accuracy, 0 recall) and never treats accuracy as a headline metric |
| Skepticism toward very high accuracy on imbalanced data | The 99.68%-accuracy SECOM paper above is a direct, citable caution against exactly the trap Project 1's RESULTS.md flags |
| Prediction from sensor data instead of physical measurement (virtual metrology) | Conceptually the same move as Project 1's defect classification and Project 3's failure-rate prediction, just applied to a continuous target elsewhere in the field |
| Uncertainty calibration / trustworthy AI as an explicit research theme | Project 3's four-method + five-seed stability check is a hand-built version of exactly this: don't trust one model's importance ranking |

### Questions for future informational interviews

1. On a dataset like SECOM, is 99%+ accuracy after oversampling ever treated
   as a red flag by reviewers, or does it get reported at face value?
2. How do you validate a virtual-metrology model in production — is spot
   physical metrology kept running indefinitely as a check, or phased out?
3. What's your team's default response to class imbalance — resampling,
   class weights, or changing the metric — and does the choice change the
   conclusions?
4. How often does feature/permutation importance actually change the physical
   parameters engineers investigate, versus just confirming what they already
   suspected?
5. What does "trustworthy AI" mean operationally in a fab — is it mostly
   about uncertainty estimates, or about audit trails for regulatory reasons?

### Sources
- [Synopsys — Machine Learning Engineer, Semiconductor Manufacturing](https://careers.synopsys.com/job/bengaluru/machine-learning-engineer-semiconductor-manufacturing/44408/83872176752)
- [UTEP AI-for-Semiconductor-Manufacturing posting, via Indeed](https://www.indeed.com/q-Data-Science-Semiconductor-jobs.html)
- [arXiv — Rare Class Prediction Model for Smart Industry in Semiconductor Manufacturing (uses SECOM)](https://arxiv.org/html/2406.04533)
- [Electronics (MDPI) — Alleviating Class-Imbalance Data of Semiconductor Equipment Anomaly Detection](https://doi.org/10.3390/electronics12030585)
- [Springer — Fault Detection in Semiconductor Manufacturing Using Advanced ML with Interpretability (uses SECOM)](https://link.springer.com/chapter/10.1007/978-3-031-83796-8_8)
- [Nature Index — Virtual Metrology for Semiconductor Manufacturing Processes](https://www.nature.com/nature-index/topics/l4/virtual-metrology-for-semiconductor-manufacturing-processes)

---

## 4. Equipment Engineer

### What the job actually involves

The center of gravity here is FDC — Fault Detection and Classification —
which several sources distinguish clearly from SPC: SPC tracks *process*
drift from measured wafer/product data, while FDC monitors *equipment*
sensor traces in real time and can trigger automated holds
[Averroes.ai, FDC System Explained](https://averroes.ai/blog/fault-detection-classification-system-fdc-explained).
A PDF Solutions technical article describes FDC engineers correlating
indicators "across tools, chambers, time periods, and affected lots" to
surface patterns like chamber-to-chamber matching gaps
[PDF Solutions, Analysis-Ready FDC in the Age of AI and Big-Data Semiconductor Manufacturing](https://www.pdf.com/analysis-ready-fdc-in-the-age-of-ai-and-big-data-semiconductor-manufacturing/).
Samsung's FDC data science posting for its Austin fab frames the job as
owning the FDC system's evolution end to end — model development,
cross-functional coordination, and continuous improvement of the alarm logic
itself [Samsung, FDC Data Science Engineer](https://www.theladders.com/job/fault-detection-classification-fdc-data-science-engineer-samsungelectronicscoltd-austin-tx_87560806).

### Common analytical problems

- Setting alarm thresholds on summary statistics of sensor traces (mean, max,
  slope, stability within a recipe step) rather than raw waveforms — the
  same "reduce the time-series to a handful of summary features" move used
  throughout this portfolio.
- Chamber matching: confirming that nominally identical chambers on the same
  tool actually behave the same way, since a matching gap is itself a
  detectable, correlatable pattern [PDF Solutions](https://www.pdf.com/analysis-ready-fdc-in-the-age-of-ai-and-big-data-semiconductor-manufacturing/).
  A Semiconductor Engineering feature notes FDC's traditional workflow was
  manual threshold-setting on min/max/mean sensor statistics, and that the
  field's current frontier is shifting FDC from reactive alarms toward
  genuinely predictive fault detection [Semiconductor Engineering, New Frontiers In Fault Detection And Classification](https://semiengineering.com/new-frontiers-in-fault-detection-and-classification/).

### Portfolio connection

| Practice from sources | This portfolio |
|---|---|
| FDC = real-time monitoring of equipment sensor traces with statistical control limits | Project 2's individuals control charts are exactly this pattern, applied retrospectively to SECOM's sensor time series |
| Correlate excursions across tools/chambers/lots to find patterns | Project 2's per-sensor excursion-vs-yield test is a simplified single-sensor version — the real workflow (per PDF Solutions) cross-references far more dimensions than SECOM's anonymized data allows |
| Threshold-based alarms on summary statistics (mean, slope, stability) | Project 2's baseline mean ± 3σ rule and linear-trend slope are the textbook version of exactly this |

### Questions for future informational interviews

1. How do you decide whether an FDC alarm should halt the tool automatically
   versus just flag for engineer review?
2. What fraction of FDC alarms turn out to be real equipment problems versus
   noise, in your experience?
3. My Project 2 found that units flagged by any monitored sensor's excursion
   failed at 8.7% versus 6.4% for unflagged units, but that difference wasn't
   statistically significant (p=0.31) — does a weak, non-significant
   sensor-to-yield link like that ever get monitored anyway, or does it need
   to clear a bar first?
4. How do you handle chamber matching in practice — is it a scheduled
   requalification, or triggered by observed drift?
5. Is the field really moving from reactive to predictive FDC, or is that
   more vendor marketing than daily reality on the floor?

### Sources
- [Averroes.ai — FDC System Explained: Fault Detection & Classification](https://averroes.ai/blog/fault-detection-classification-system-fdc-explained)
- [PDF Solutions — Analysis-Ready FDC in the Age of AI and Big-Data Semiconductor Manufacturing](https://www.pdf.com/analysis-ready-fdc-in-the-age-of-ai-and-big-data-semiconductor-manufacturing/)
- [Samsung — Fault Detection & Classification (FDC) Data Science Engineer](https://www.theladders.com/job/fault-detection-classification-fdc-data-science-engineer-samsungelectronicscoltd-austin-tx_87560806)
- [Semiconductor Engineering — New Frontiers In Fault Detection And Classification](https://semiengineering.com/new-frontiers-in-fault-detection-and-classification/)

---

## 5. Semiconductor Researcher

### What the job actually involves

At imec (a leading semiconductor R&D institute, not a manufacturer), process
development and metrology roles are described as designing experiments,
qualifying tools and processes, troubleshooting characterization issues, and
reporting results "to various organizational levels both internally as well
as to customers" [imec, Process Engineer AFM](https://www.imec-int.com/en/work-at-imec/job-opportunities/process-engineer-afm).
Metrology leadership postings emphasize driving innovation in *measurement
strategy itself* — not just running existing tools, but deciding what and
how to measure as nodes advance [imec, Process Engineering Team Lead — Metrology Engineering](https://www.imec-int.com/en/work-at-imec/job-opportunities/rd-team-leader-metrology-engineering).
A Micron metrology process-development posting adds overlay optimization and
process-window analysis to the list, alongside device physics and
statistical methods [Micron, Metrology Process Engineer — Technology Development](https://careers.micron.com/careers/job/41931961).

### Common analytical problems

- Deciding what to measure and how often, given that physical metrology
  is costly and slow — the direct motivation for the virtual-metrology
  research area described in Section 3.
- Publishing and defending experimental design to both internal
  stakeholders and external customers — reproducibility and clear reporting
  matter as much as the result.
- Working at the edge of what current process windows can achieve, which
  means results are often marginal and statistically noisy rather than
  clean-cut — closer to Project 2 and 3's borderline p-values than to a
  textbook clean result.

### Portfolio connection

| Practice from sources | This portfolio |
|---|---|
| Defining what to measure, given metrology cost constraints | Project 2's choice of 15 sensors (lowest missingness, non-constant) is a simple version of the same tradeoff every metrology team makes at scale |
| Process-window analysis | Project 3's decile failure-rate curves are exactly a process-window question: where does risk concentrate across a sensor's operating range? |
| Communicating marginal, statistically noisy results honestly | Project 2's stability-vs-yield findings (2 of 15 sensors significant at p<0.05, only 1 surviving Bonferroni) are reported as marginal, not oversold — matching how a careful researcher would present a borderline result |

### Questions for future informational interviews

1. How do you decide a new measurement approach is worth the metrology cost
   versus sticking with an existing (cheaper, slower) method?
2. When a result is statistically borderline, like my Project 2's single
   Bonferroni-surviving sensor out of 15 tested, how does that get reported
   internally — is it published as a finding, a hypothesis, or shelved?
3. How much of process-window characterization is now virtual metrology
   versus physical measurement, and is that ratio still shifting?
4. What does peer review / internal review of a marginal experimental result
   actually look like at a place like imec?
5. How do you talk to a "customer" (an outside company) about a result that's
   real but not yet actionable?

### Sources
- [imec — Process Engineer AFM](https://www.imec-int.com/en/work-at-imec/job-opportunities/process-engineer-afm)
- [imec — Process Engineering Team Lead, Metrology Engineering](https://www.imec-int.com/en/work-at-imec/job-opportunities/rd-team-leader-metrology-engineering)
- [Micron — Metrology Process Engineer, Technology Development](https://careers.micron.com/careers/job/41931961)

---

## 6. Industry Analyst

### What the job actually involves

TechInsights' process-analyst postings describe reverse-engineering and
comparing manufacturing processes across companies, then producing reports
that "uncover memory technology trends" and "compare innovations across
manufacturers" for clients [TechInsights, Senior Process Analyst, via Lensa](https://lensa.com/job-v1/techinsights/remote/senior-business-process-analyst/74d3901e9005341559680fb683f5da4e).
A related economics-analyst posting cross-correlates financial data against
internal manufacturing-cost models to calibrate them against real capacity,
capex, depreciation and margin data [TechInsights, Senior Analyst, Semiconductor Manufacturing Economics](https://techinsights.applytojob.com/apply/3y8PuAFUNW/Senior-Analyst-Semiconductor-Manufacturing-Economics).
SEMI's market-intelligence arm tracks fab-level capacity and equipment
spending quarterly across hundreds of individual fabs and companies
[SEMI, Market Intelligence](https://www.semi.org/en/products-services/market-intelligence).

### A concrete, sourced numbers example

Rather than paraphrase generic "the industry is growing" claims, here is what
one recent workforce analysis actually reports, with figures traceable to
primary government and industry sources: U.S. semiconductor manufacturing
employment (NAICS 3344) stood at 368,400 in March 2026, down from a 2023 peak
of roughly 401,000 — while the SIA-Oxford Economics 2023 study still projects
115,000 new industry jobs by 2030, of which roughly 67,000 are at risk of
going unfilled due to pipeline (not wage) constraints. The same report cites
average hourly earnings of $57.78 for semiconductor and related device
manufacturing (NAICS 334413) as of February 2026 [Amtec, The State of the U.S. Semiconductor Manufacturing Workforce (2026 Benchmark Report)](https://www.amtec.co/blog/semiconductor-workforce-report),
citing [BLS CES](https://data.bls.gov/timeseries/CES3133440001) and the
[SIA 2025 Factbook](https://www.semiconductors.org/wp-content/uploads/2025/05/2025-SIA-Factbook-FINAL-1.pdf)
as primary sources. This is a useful update to and cross-check against the
figures already compiled in `reports/industry-trends-comparison.md`.

### Common analytical problems

- Distinguishing *authorized* from *appropriated* from *awarded* from
  *disbursed* government funding — a distinction the Amtec report stresses
  because conflating them overstates near-term hiring demand.
- Reconciling two different "size of the workforce" numbers (BLS's narrower
  NAICS 3344 count vs. SIA's broader industry-defined figure) that are both
  correct but measure different things.
- Forecasting under genuine policy uncertainty rather than presenting a
  single point estimate as fact.

### Portfolio connection

| Practice from sources | This portfolio |
|---|---|
| State the scope and source of every figure explicitly | This portfolio's `RESULTS.md` files follow the same discipline — every number traceable to `results.json`, reproducible with `random_state=42` |
| Reconcile multiple estimates rather than picking one | Project 3's four-method ranking comparison is the same instinct applied to feature importance instead of workforce statistics |
| Treat a borderline or uncertain figure as uncertain, not rounded to certainty | Directly mirrors this portfolio's practice of reporting p=0.309 as "not significant" rather than reframing it as a finding |

### Questions for future informational interviews

1. When two credible sources report different numbers for the same thing
   (like BLS's 368,400 vs. SIA's 345,000 for the U.S. semiconductor
   workforce), how do you decide which to lead with in a client report?
2. How do you calibrate a manufacturing-cost model against real financial
   data — is it mostly reconciliation, or genuine estimation?
3. Given the CHIPS Act funding changes in 2025, how much of your workforce/
   capacity forecasting had to be redone versus just re-captioned?
4. What's the actual reliability track record of semiconductor demand
   forecasts 2–3 years out?
5. How do you weigh a company's own announcements against independent
   verification (e.g., TechInsights' reverse-engineering) when they conflict?

### Sources
- [TechInsights — Senior Process Analyst, NAND (via Lensa)](https://lensa.com/job-v1/techinsights/remote/senior-business-process-analyst/74d3901e9005341559680fb683f5da4e)
- [TechInsights — Senior Analyst, Semiconductor Manufacturing Economics](https://techinsights.applytojob.com/apply/3y8PuAFUNW/Senior-Analyst-Semiconductor-Manufacturing-Economics)
- [SEMI — Market Intelligence](https://www.semi.org/en/products-services/market-intelligence)
- [Amtec — The State of the U.S. Semiconductor Manufacturing Workforce (2026 Benchmark Report)](https://www.amtec.co/blog/semiconductor-workforce-report)
- [BLS — CES3133440001 (NAICS 3344 employment series)](https://data.bls.gov/timeseries/CES3133440001)
- [SIA — 2025 Factbook](https://www.semiconductors.org/wp-content/uploads/2025/05/2025-SIA-Factbook-FINAL-1.pdf)

---

## 7. Cross-role synthesis: industry practice → this portfolio

| Industry practice (sourced above) | Project | This portfolio's evidence |
|---|---|---|
| Monitor sensor/process variables for excursions (all 6 roles) | Project 2 | Individuals control charts, 15 sensors, ±3σ limits |
| Investigate abnormal sensor behavior before acting | Project 2 | 5/15 sensors trend at p<0.001; only 1 sensor's yield link survives Bonferroni |
| Prioritize which parameters get engineering attention (Yield Eng., Process Eng.) | Project 3 | 4-method ranking comparison; consensus = 2 of 442 sensors |
| Treat class imbalance as the central ML challenge, not a footnote (Data/ML Eng.) | Project 1 | Always-pass baseline reported explicitly; RF's default-threshold failure documented, not hidden |
| Be skeptical of very high accuracy on imbalanced manufacturing data (Data/ML Eng.) | Project 1 | Same SECOM dataset, published elsewhere at 99.68% accuracy post-SMOTE — a direct, citable caution |
| FDC-style threshold alarms on summary sensor statistics (Equipment Eng.) | Project 2 | Rolling mean/std, baseline ± 3σ rule |
| Characterize where in a process window risk concentrates (Researcher) | Project 3 | Decile failure-rate curves, threshold-like (not linear) shape |
| Avoid treating correlation as causation; DOE is the confirmatory step (all 6 roles) | Projects 1–3 | Stated explicitly in every `CONCLUSIONS.md` "what I'd do next" section |
| State the scope and provenance of every figure; reconcile conflicting estimates (Industry Analyst) | Whole repo | Every `RESULTS.md` traceable to `results.json`; MD5-verified data source |

---

## 8. Limitations of this research

- **This is not primary research.** Every claim traces to a public document,
  most of them job postings — which describe what a company wants a role to
  do, not necessarily what any individual in that role actually experiences
  day to day. Treat the "common analytical problems" sections as informed
  hypotheses to test in a real conversation, not settled facts.
- **Selection bias toward large, English-language-documented employers**
  (Micron, Samsung, TSMC-adjacent, imec, TechInsights). Smaller fabs, OSAT
  (assembly/test) houses, and non-English-language sources are
  underrepresented.
- **No source here is a real-time snapshot of any single person's job.**
  The workforce report (Section 6) is the most rigorously sourced document
  in this file and should be weighted accordingly; several job-posting
  citations are illustrative rather than representative.
- **The genuine next step is still what `progress.md` asks for**: five real
  informational interviews. This document exists to make those conversations
  sharper — arriving with informed questions instead of generic ones — not
  to replace them.
