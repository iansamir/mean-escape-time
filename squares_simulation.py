from escape_time import escape_box, draw_box
import pandas as pd

# Only square boxes (i, i)
box_dimensions = [(i, i) for i in range(2, 11)]

def simulate(box, trials):
    return sum(escape_box(box) for _ in range(trials)) / trials

num_trials = 10_000
results = []

for dim in box_dimensions:
    n, _ = dim
    box = draw_box(n, n)
    mean_time = simulate(box, num_trials)
    results.append(mean_time)

# Build DataFrame with just simulated results
results_df = pd.DataFrame({
    "dimensions": box_dimensions,
    "mean_escape_time": results,
})

# Compute ratios vs the smallest square (baseline)
baseline = results_df["mean_escape_time"].iloc[0]
results_df["ratio_vs_first"] = results_df["mean_escape_time"] / baseline

# Compute normalized escape times (E_n / n^2)
results_df["scaled_by_n2"] = [
    results_df["mean_escape_time"].iloc[i] / (box_dimensions[i][0] ** 2)
    for i in range(len(results_df))
]

# Print results
for i in range(len(results_df)):
    dims = results_df["dimensions"][i]
    mean_time = results_df["mean_escape_time"][i]
    ratio = results_df["ratio_vs_first"][i]
    scaled = results_df["scaled_by_n2"][i]
    print(dims, 
          round(mean_time, 3), 
          "ratio vs first:", round(ratio, 3), 
          "E/n^2:", round(scaled, 3))

