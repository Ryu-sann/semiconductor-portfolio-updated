# Exercise Set 4 — Visualization

Every figure must have a title, axis labels, and units where applicable — report-quality, not scratch plots. Save each as PNG into `learning-log/exercises/solutions/week4/figures/`.

### 1. Yield over time (easy)
Line plot of weekly yield % from Exercise Set 2 #5. Add a horizontal reference line at the overall average yield.

### 2. Sensor distribution (easy)
Histogram + KDE (seaborn `histplot` with `kde=True`) of one cleaned sensor, with vertical lines at mean ± 3σ.

### 3. Pass vs. fail comparison (medium)
Side-by-side boxplots (seaborn) of your top-3 discriminating sensors, split by pass/fail. One figure, three subplots, shared style.

### 4. Missingness heatmap (medium)
Heatmap showing missing-value patterns across the 40 most-missing columns (hint: `df.isna()` → heatmap). What structure do you notice — random or blocky?

### 5. Correlation heatmap (medium-hard)
Annotated seaborn heatmap of the 30-sensor correlation matrix from Exercise Set 3 #5, with a diverging colormap centered at 0.

### 6. Interactive dashboard-lite (hard)
With Plotly Express, build an interactive scatter of two chosen sensors, colored by pass/fail, with hover text showing the timestamp. Export to `sensor-scatter.html`.

### 7. Figure critique (capstone)
Pick your best and worst figure from above. In `week4-critique.md`, write 3–4 sentences each on what makes the good one effective and how you'd fix the weak one. (Communicating figures is half the job in yield engineering.)

**When done:** commit and tick `progress.md`, then take the self-check.
