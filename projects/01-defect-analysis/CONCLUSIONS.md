# Conclusions — Project 1

> **DRAFT — rewrite this in your own words before submitting.** Every number here
> is real and comes from `RESULTS.md` / `results.json`, but the interpretation is
> the graded part of the award and it needs to be yours. Read the results, argue
> with the draft, and replace the wording with what you actually think.

## What I found

Out of 590 sensors, 116 carry no information at all (constant or entirely
missing) and 148 were dropped by the cleaning rules — a quarter of the
instrumentation contributed nothing to the analysis. Of the 442 sensors that
survived, 56 separate failing from passing units at p < 0.05 in the training
split, against roughly 22 expected by chance; after Benjamini–Hochberg
correction 17 hold up at q < 0.10. So the signal is real but thin.

Both models land in the same place: ROC-AUC 0.752 for logistic regression and
0.771 for the random forest on held-out data. The precision–recall picture is
the honest one. At a threshold tuned to catch about two-thirds of failures, the
logistic model finds 21 of 31 true failures but raises 100 false alarms out of
440 good units — precision 0.17, meaning roughly five investigations per real
defect found.

The most instructive result was the random forest at its default threshold: it
predicted "pass" for every one of the 471 test units, scoring 93.4% accuracy
while catching zero defects. `class_weight="balanced"` did not prevent that;
the decision threshold had to be moved to 0.095 by hand.

## What it means

For a process engineer, this model is not a disposition tool — precision 0.17
means it would be wrong about five times out of six when it flags a unit. It is
plausible as a *triage* signal: a way to order which units or lots get looked at
first when inspection capacity is limited, where a 3× enrichment over the 6.6%
base rate has some value and a false alarm costs an inspection rather than a
scrapped part.

The more transferable finding is about metric choice. A model with 93.4%
accuracy that catches nothing at all is the default outcome here, not an edge
case. On imbalanced manufacturing data, recall, precision and the false-alarm
rate are the numbers that describe what the model actually does.

## Limitations

- **Anonymized sensors.** sensor_129 cannot be traced to a physical parameter,
  so nothing here can be turned into a process action without the fab's own
  sensor map.
- **Observational data.** These are associations. A sensor that separates the
  classes may be measuring a consequence of the same upstream problem that
  caused the failure, not the cause.
- **31 test failures.** Every test-set metric rests on 31 positives, so the
  confidence interval on recall is wide — a handful of units moving across the
  threshold changes it materially.
- **Correlated sensors.** Many SECOM sensors move together, so which member of a
  correlated group ranks highest is close to arbitrary (Project 3 quantifies this).
- **One tool, one period, 2008.** Nothing here should be assumed to generalize to
  another line or a modern node.

## What I'd do next

1. Cross-reference the 17 FDR-surviving sensors against tool, chamber, recipe and
   lot IDs — information SECOM does not include but any real fab has.
2. Report metrics with confidence intervals via repeated stratified CV rather
   than a single split.
3. Set the threshold from an explicit cost ratio (cost of a missed defect vs.
   cost of an unnecessary inspection) instead of picking a recall target.
4. Test whether the missingness pattern itself is predictive — 4.5% of cells are
   absent and that may encode which recipe or tool ran.
