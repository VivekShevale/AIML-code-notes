"""
Topic: statistics module
------------------------
Basic descriptive statistics on lists of numbers (for big data, use NumPy/Pandas).

| Function              | Meaning                                         |
|-----------------------|-------------------------------------------------|
| mean / fmean          | average (fmean is faster, always float)         |
| median                | middle value (average of two middles if even)   |
| median_low / high     | lower / higher middle value                     |
| mode / multimode      | most common value(s)                            |
| pstdev / stdev        | population / sample standard deviation          |
| pvariance / variance  | population / sample variance                    |
| quantiles(data, n=4)  | cut points (quartiles by default)               |
| correlation, linear_regression | relationship between two lists (3.10+) |
"""

import statistics as st

marks = [72, 85, 90, 66, 85, 78, 95]

# 1. Central tendency
print(st.mean(marks))                   # 81.57142857142857
print(st.median(marks))                 # 85
print(st.median([1, 2, 3, 4]))          # 2.5
print(st.median_low([1, 2, 3, 4]), st.median_high([1, 2, 3, 4]))   # 2 3
print(st.mode(marks))                   # 85
print(st.multimode([1, 1, 2, 2, 3]))    # [1, 2]

# 2. Spread
print(round(st.pstdev(marks), 2))       # 9.42   (whole population)
print(round(st.stdev(marks), 2))        # 10.18  (sample: divides by n-1)
print(round(st.variance(marks), 2))     # 103.62
print(max(marks) - min(marks))          # 29     (range)

# 3. Quartiles
print(st.quantiles(marks, n=4))         # [72.0, 85.0, 90.0]

# 4. Correlation and simple linear regression
hours = [1, 2, 3, 4, 5]
score = [52, 58, 65, 70, 78]
print(round(st.correlation(hours, score), 3))   # 0.998
slope, intercept = st.linear_regression(hours, score)
print(round(slope, 2), round(intercept, 2))     # 6.4 45.4
print("Predicted for 6 hours:", round(slope * 6 + intercept, 1))   # Predicted for 6 hours: 83.8

# 5. Practical: z-score normalization (feature scaling)
mu, sigma = st.mean(marks), st.pstdev(marks)
z = [round((m - mu) / sigma, 2) for m in marks]
print(z)                                # [-1.02, 0.36, 0.89, -1.65, 0.36, -0.38, 1.42]

# 6. Error on empty data
try:
    st.mean([])
except st.StatisticsError as e:
    print("Error:", e)                  # Error: mean requires at least one data point
