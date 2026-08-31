# Conclusions — Project 3

> **DRAFT — rewrite in your own words.** Numbers verified in `RESULTS.md`.

## What I found

I ranked 442 sensors four ways and the headline result is how little the methods
agree. Correlation and the t-test track each other closely (ρ = 0.881), which is
unsurprising since both measure linear class separation. But correlation and
permutation importance correlate at ρ = −0.002 — effectively no relationship at
all across 442 sensors. The four top-15 lists between them name 43 different
sensors.

Two sensors survive every method: **sensor_59 and sensor_103**, both top-3 under
all four. Two more (sensor_510, sensor_129) appear in three of four lists but sit
at rank 314 and rank 85 under permutation importance, which is the only method
evaluated on data the model never saw.

Refitting the forest under five different random splits gave a mean top-15
overlap of 7.3 of 15. About half of any single importance list is split noise.

The decile curves make the shape concrete: sensor_59's failure rate is 1.9% in
its lowest decile and 16.6% in its highest, an 8.7× spread, but the rise is
concentrated in the top two deciles rather than spread evenly. Same pattern for
sensor_103 (7.5×) and sensor_510 (8.0×).

## What it means

If I had run only a random forest and reported its top 15, I would have handed
an engineer a list of which roughly half would change if I reran with a different
seed. Cross-checking methods is not thoroughness for its own sake here; it is the
difference between a defensible shortlist and a plausible-looking one.

The prioritized list I would actually defend is **sensor_59 and sensor_103, and
nothing else with confidence.** They are the only sensors robust to method choice
and to seed. sensor_130 and sensor_205 are worth a second tier — stable across
all five seeds — but they do not survive the univariate methods.

The threshold-like decile shape matters operationally. If failure rate only rises
in the top 20% of a sensor's range, the useful control action is a limit or an
alarm, not a shift in the target value. And "prioritize sensor_59" means *this is
the first parameter I would spend investigation time on*, not *turn this knob*.
Nothing in observational fab data licenses the second reading.

## Prioritized recommendations

1. **Investigate sensor_59 and sensor_103 first.** Map both to physical
   parameters, then check them against tool, chamber, recipe and maintenance
   logs before drawing any process conclusion.
2. **Treat them as threshold parameters.** The signal is concentrated in the top
   deciles, so an upper control limit is the natural monitoring response.
3. **Cross-reference with Project 2.** A sensor that is both failure-associated
   and drifting is a stronger production-monitoring candidate than either alone.
4. **Confirm with a designed experiment.** A DOE varying the physical parameter
   behind sensor_59 across its range, with everything else held fixed, is the
   only thing here that would establish causation. Until then this is a
   hypothesis list.

## Limitations

- **Correlation is not causation**, and this is observational line data. A
  high-ranking sensor may be measuring a downstream symptom of the real cause.
- **Correlated sensors split credit.** Tree importances distribute weight
  arbitrarily among correlated features, so a genuinely important parameter can
  rank low because a near-duplicate absorbed its splits.
- **104 failures total.** Every ranking rests on a small positive class.
- **Anonymized sensors** cannot be acted on without the fab's own mapping.
- **Permutation importance was scored on one held-out split** with 8 repeats.
  More repeats and repeated splits would tighten it.
