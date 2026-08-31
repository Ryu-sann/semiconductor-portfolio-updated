# Exercise Set 1 — Python Basics
Work in a Jupyter notebook or `.py` files. Difficulty increases; do them in order.

### 1. Wafer lot parser (easy)
You receive lot IDs as strings like `"LOT2026-FAB3-0042"`. Write a function `parse_lot(lot_id)` that returns a dict: `{"year": 2026, "fab": "FAB3", "serial": 42}`. Handle bad input by returning `None`.

### 2. Pass/fail counter (easy)
Given a list like `results = [1, -1, -1, 1, 1, -1, 1]` (1 = pass, -1 = fail, matching SECOM's label convention), write a function that returns the pass count, fail count, and yield percentage rounded to 1 decimal.

### 3. Sensor reading cleaner (medium)
Given a list of sensor readings that may contain `None` and strings like `"NaN"`, write a function that returns only valid floats, plus a count of how many values were dropped. Use a list comprehension where sensible.

### 4. Rolling window (medium)
Without NumPy, write `rolling_mean(values, window)` that returns a list of moving averages. Test with window sizes 3 and 5 on 20 fake temperature readings you generate with the `random` module.

### 5. Reading SECOM labels (medium-hard)
`secom_labels.data` has lines like `-1 "19/07/2008 11:55:00"`. Write a script that reads the file with plain Python (no pandas yet), counts passes vs. fails, and finds the date range of the data. Hint: `str.split()` and slicing.

### 6. Mini lot report (hard)
Combine 1–5: read the labels file, and print a small formatted report — total units, yield %, first/last timestamp, and a warning line if yield is below 95%. Structure it with functions and a `main()` guard (`if __name__ == "__main__":`).

**When done:** commit your solutions to `learning-log/exercises/solutions/week1/` and check the box in `progress.md`.
