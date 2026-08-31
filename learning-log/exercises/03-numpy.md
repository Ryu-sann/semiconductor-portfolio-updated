# Exercise Set 3 — NumPy & Statistics

### 1. Array warm-up (easy)
Create a 1567×590 array of random normals to mimic SECOM's shape. Without loops, compute per-column mean and std, and standardize the whole array (z-scores). Verify column means ≈ 0.

### 2. Broadcasting (easy)
Each of 590 sensors has a calibration offset (a length-590 vector). Subtract all offsets from the full matrix in one line. Explain in a comment why this works (broadcasting rules).

### 3. Control limits (medium)
Take one real SECOM sensor column (cleaned). Compute mean and σ, then flag every reading outside mean ± 3σ. What fraction of readings are out of control? Repeat with ±2σ.

### 4. Percentiles and outliers (medium)
Implement IQR-based outlier detection (below Q1 − 1.5·IQR or above Q3 + 1.5·IQR) for the same sensor. Compare the number of outliers found vs. the 3σ rule and write one sentence on why they differ.

### 5. Correlation structure (medium-hard)
On 30 cleaned SECOM sensors, compute the correlation matrix with `np.corrcoef`. Find the pair with the highest absolute correlation (excluding the diagonal). What might highly correlated sensors mean physically in a fab?

### 6. Hypothesis test (hard)
Using `scipy.stats.ttest_ind`, test whether your top sensor from Exercise Set 2 #6 differs significantly between pass and fail units (use `equal_var=False`). Report t, p, and a plain-English interpretation. Then apply a Bonferroni correction logic: if you tested all 590 sensors, what p-threshold would you need at α = 0.05, and why?

**When done:** commit to `learning-log/exercises/solutions/week3/` and tick `progress.md`.
