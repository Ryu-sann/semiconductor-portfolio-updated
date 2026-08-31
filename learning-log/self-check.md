# Month 1 Self-Check
Answer from memory, in your own words, before starting Month 2. Write answers below each question and commit this file.

**1.** What's the difference between `df.loc[]` and `df.iloc[]`, and when would each fail silently vs. raise an error?

> Answer: .loc = label-based (inclusive slicing); .iloc = position-based (exclusive slicing, like Python).

**2.** SECOM has columns that are 90% NaN. Give two different ways to handle heavily missing columns, and one reason median-fill can be safer than mean-fill for sensor data.

> Answer: - Drop columns above a missingness threshold (e.g. >90% NaN). Impute (median/KNN) + add a "was_missing" flag column. Median is safer than mean because sensor data often has outliers/spikes that skew the mean; median is robust to them. 

**3.** Explain NumPy broadcasting in one paragraph, and why `matrix - offsets` works when `matrix` is (1567, 590) and `offsets` is (590,), but fails if `offsets` is (1567,).

> Answer: NumPy aligns shapes from the right; dimensions must match or be 1, and mismatched size-1 dims are "stretched" without copying data. offsets (590,) aligns with matrix's last dim (590) and broadcasts across rows. offsets (1567,) doesn't match the last dim (590) or equal 1, so it errors.

**4.** What does `groupby("label").mean()` actually do under the hood (split–apply–combine), and why is comparing group means alone not enough to say a sensor "predicts" failure?

> Answer: Split rows into groups by label → compute mean within each group → combine into one result. Comparing means alone isn't enough because it ignores overlap/spread between groups, has no significance test, and is sensitive to small-sample noise (especially with SECOM's rare failure class) — a mean gap doesn't prove the sensor separates pass/fail reliably. 

**5.** A process engineer asks: "This sensor's readings drifted outside ±3σ five times last week — is the process broken?" What statistical concepts would you use to answer, and what would you check first?

> Answer: I'll check how many total readings that week (expect ~0.27% beyond ±3σ by chance alone), whether the 5 points are clustered (real shift) or scattered (noise), whether the baseline mean/σ are current and valid, whether the sensor's distribution is roughly normal, and whether it's a real process shift vs. a sensor/measurement glitch.
