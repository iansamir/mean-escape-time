from escape_time import escape_box, draw_box
import pandas as pd
import math 

# box_dimensions = [(i, j) for i in range(1, 10) for j in range(1, 10)]
box_dimensions = [(i, j) for i in range(5, 11) for j in range(i, 11)]

def simulate(box, trials):
    return sum(escape_box(box) for _ in range(trials)) / trials

num_trials = 100_000
results = []
ratio = [] 

for dim in box_dimensions:
    m, n = dim
    box = draw_box(m, n)
    mean_time = simulate(box, num_trials)
    results.append(mean_time)
    ratio.append(mean_time / (m**2 + n**2)) 

results_df = pd.DataFrame({
    "dimensions": box_dimensions,
    "mean_escape_time": results,
    "ratio": ratio 
})

print("\n\n") 
print("dimensions | mean_escape_time | ratio mean time / (m^2 + n^2)") 
print("\n\n") 
for i in range(len(results_df["dimensions"])): 
    print(results_df["dimensions"][i], results_df["mean_escape_time"][i], results_df["ratio"][i])

