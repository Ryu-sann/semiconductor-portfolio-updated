# Exercise Set 2 — Pandas (SECOM dataset)
Dataset: `secom.data` (1567 rows × 590 sensor columns, space-separated, no header) and `secom_labels.data`.

### 1. Load and inspect (easy)
Load `secom.data` into a DataFrame with columns named `sensor_0 … sensor_589`, and the labels file into a DataFrame with columns `label` and `timestamp` (parse the timestamp as datetime). Report shape, dtypes, and memory usage.

### 2. Missing data audit (easy)
SECOM is famously full of NaNs. Compute per-column missing percentage. How many columns are >50% missing? Plot nothing yet — just produce a sorted Series of the 20 worst columns.

### 3. Cleaning strategy (medium)
Drop columns with >40% missing values and columns with zero variance (constant sensors carry no information). Fill remaining NaNs with each column's median. Report how many columns survive.

### 4. Join and group (medium)
Concatenate the sensor data with the labels. Group by `label` and compare the mean of 5 sensors of your choice between pass and fail units. Which shows the biggest relative difference?

### 5. Time-based analysis (medium-hard)
Set the timestamp as index. Resample to weekly counts of total units and failed units, and compute weekly yield. In which week was yield the worst?

### 6. Top suspicious sensors (hard)
For every surviving sensor, compute the absolute difference between its mean in the pass group and fail group, scaled by its overall std (a crude effect size). Return the top 10 sensors as a tidy DataFrame with columns `sensor`, `effect_size`. You'll reuse this in Project 1.

**When done:** commit to `learning-log/exercises/solutions/week2/` and tick `progress.md`.
