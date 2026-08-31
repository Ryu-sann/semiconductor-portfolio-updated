# Conclusions — Project 2

> **DRAFT — rewrite in your own words.** Numbers are verified (`RESULTS.md`);
> the interpretation should be yours.

## What I found

Over the 89-day run, weekly yield swings between 76.9% and 98.9% around a 93.4%
average, so there is something time-varying to explain. Among the 15
best-populated sensors, 5 show a statistically significant linear trend at
p < 0.001. The clearest case is sensor_393, which declines by 0.74 baseline
standard deviations per 1,000 units with r = −0.335 and p ≈ 2e-42 — the kind of
slow monotonic slide that consumable depletion, chamber seasoning or a drifting
calibration would produce.

But drift was slow rather than dramatic. Only 1 of 15 sensors had a 50-unit
rolling mean that left the baseline ±2σ band at any point, and the median
out-of-control rate was 0.51% against 0.27% expected for a stable normal
process.

The link to yield is where I expected a clean result and did not get one. Units
flagged by at least one monitored sensor failed at 8.70% versus 6.44% for
unflagged units — the right direction, but z = 1.02, p = 0.309. Per sensor, only
sensor_114 survives Bonferroni correction (3 of 7 out-of-control units failed,
42.9% vs 6.5%, p = 1.1e-04), and n = 7 is far too small to lean on.

## What it means

Two separate things are true here, and keeping them apart is the point. Several
sensors are genuinely drifting — sensor_393 unambiguously so. And that drift
does **not** demonstrably explain the yield variation in this dataset. A drifting
sensor is a maintenance and control question in its own right; whether it costs
yield is a different question that this data cannot settle.

The practical version: sensor_393's trend is worth an engineer's attention
because a parameter moving three quarters of a sigma per thousand units will
eventually leave its process window regardless of what it does to yield today.
sensor_114 is worth attention for the opposite reason — its excursions are rare
but three of seven ended in failure, which is a testable hypothesis about an
excursion mode even though seven events prove nothing.

## Limitations

- **No tool, chamber or lot identifiers.** Drift caused by one chamber in a
  multi-chamber tool is invisible when readings are pooled.
- **Baseline assumption.** Control limits come from the first 313 units. If the
  process was already out of control at the start of the run, every limit is wrong.
- **Multiple testing.** 15 sensors × several tests; I applied Bonferroni for the
  yield linkage but the drift screen is uncorrected.
- **Low power.** Out-of-control counts run from 4 to 28 units. These proportion
  tests could not detect a moderate effect even if one existed.
- **Independence.** Consecutive units from the same lot are not independent
  observations, which the z-tests assume.

## What I'd do next

1. Add Western Electric run rules (7-in-a-row on one side, 2-of-3 beyond 2σ)
   rather than relying on the 3σ rule alone, which is deliberately insensitive
   to exactly the slow drift found here.
2. Use EWMA or CUSUM charts, which are designed to catch small sustained shifts.
3. Re-baseline periodically instead of holding the first 313 units fixed for the
   whole quarter.
4. Ask whether the drifting sensors are ones Project 1 and Project 3 flagged as
   failure-associated — the intersection of "predictive" and "unstable" is the
   set worth monitoring in production.
