# Formal Analysis Report 2 — Yield Optimization: Ranking Process Parameters by Impact

**Author:** Ryunosuke Tago · **Date:** ____ · **Project:** `projects/03-yield-optimization/`

> **Draft with verified numbers**, reproduced by `projects/03-yield-optimization/analysis.py`
> (`RESULTS.md` / `results.json`). Rewrite the interpretation in your own words.

## 1. Objective
Determine which process parameters (sensors) are most associated with yield loss in
the SECOM production data, using multiple independent ranking methods, in order to
prioritize where process-engineering investigation should be directed first.

## 2. Methodology
After the Project 1 cleaning pipeline (442 sensors retained), sensors were ranked by
four methods: (A) point-biserial correlation with the fail label, (B) Welch t-test
effect size, (C) random-forest impurity importance, and (D) permutation importance
scored as the mean drop in **held-out ROC-AUC** — the only method evaluated on data
the model never saw. Agreement was measured by Spearman rank correlation across all
442 sensors and by top-15 set overlap. The forest was then refit under five
different random splits to separate real signal from split noise, and the consensus
sensors were characterized with decile failure-rate curves.

## 3. Findings
- **The methods disagree sharply.** Correlation and the t-test agree (ρ = 0.881),
  as expected since both measure linear separation. But correlation and permutation
  importance correlate at **ρ = −0.002**, and RF impurity against permutation at
  ρ = 0.078. The four top-15 lists name **43 distinct sensors** where perfect
  agreement would name 15.
- **Consensus.** Only **sensor_59 and sensor_103** appear in all four top-15 lists,
  and both rank top-3 under every method. sensor_510 and sensor_129 appear in three
  of four — but rank 314th and 85th under permutation importance, which is the
  reason not to trust a simple three-of-four vote.
- **Stability.** Across five random splits, the mean overlap between any two
  forest top-15 lists is **7.3 of 15**. About half of a single importance list is an
  artifact of the split. Only sensor_59, sensor_103, sensor_130 and sensor_205 appear
  under all five seeds.
- **Shape of the relationship.** Failure rate rises from 1.91% in sensor_59's lowest
  decile to **16.56%** in its highest — an 8.7× spread against a 6.64% base rate
  (sensor_103: 7.5×; sensor_510: 8.0×). The rise is not proportional: the first
  eight deciles are flat-to-noisy and the increase is concentrated in the top two.
  This is **threshold-like**, not monotonic-linear behaviour.
- **Model context.** The random forest reaches ROC-AUC 0.774 on held-out data, so
  these rankings come from a model with real but modest discriminative power.

## 4. Recommendations
1. **Investigate sensor_59 and sensor_103 first.** They are the only sensors robust
   to both method choice and random seed. Map them to physical parameters and check
   them against tool, chamber, recipe and maintenance records before concluding
   anything about the process.
2. **Monitor them as threshold parameters, not target parameters.** Because risk is
   concentrated in the upper deciles, an upper control limit or SPC alarm is the
   appropriate response — cross-referenced with the drift findings in Project 2,
   where the intersection of "failure-associated" and "unstable" identifies the
   strongest production-monitoring candidates.
3. **Confirm causation by designed experiment.** A DOE varying the parameter behind
   sensor_59 across its range with other conditions held fixed is the only step here
   that would convert an association into a cause. Nothing in this report justifies
   a process change on its own.

## 5. Limitations
These rankings identify **candidates for investigation, not causes**. The data are
observational; sensors are anonymized; many are mutually correlated, so importance
methods split credit among near-duplicates and a genuinely important parameter can
rank low because a correlated twin absorbed its splits; the entire analysis rests on
104 failures; and permutation importance was scored on a single held-out split with
8 repeats. Any process change must be validated experimentally.
