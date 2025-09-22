from escape_time import escape_box, draw_box
import pandas as pd
import math 

# box_dimensions = [(i, j) for i in range(1, 10) for j in range(1, 10)]
box_dimensions = [(i, j) for i in range(5, 11) for j in range(i, 11)]

def simulate(box, trials):
    return sum(escape_box(box) for _ in range(trials)) / trials

num_trials = 10_000
results = []
expected = [] 

for dim in box_dimensions:
    m, n = dim
    box = draw_box(m, n)
    mean_time = simulate(box, num_trials)
    # expected_time = round((4/ math.pi**2) * 1/(1/(2*m+1)**2 + 1/(2*n+1)**2), 3)  
    expected_time = (4/(math.pi**2)) * 1 / (1/(2*m+1)**2 + 1/(2*n+1)**2)
    results.append(mean_time)
    expected.append(expected_time) 

results_df = pd.DataFrame({
    "dimensions": box_dimensions,
    "mean_escape_time": results,
    "expected_escape_time": expected 
})

for i in range(len(results_df["dimensions"])): 
    print(results_df["dimensions"][i], results_df["mean_escape_time"][i], results_df["expected_escape_time"][i])

