import numpy as np
import time

# ---------------- Task 1 ----------------
temps_celsius = np.array([22, 25, 28, 24, 26])
temps_fahrenheit = temps_celsius * 1.8 + 32

print("Celsius:", temps_celsius)
print("Fahrenheit:", temps_fahrenheit)

average_fahrenheit = round(np.mean(temps_fahrenheit), 1)
print("Average Fahrenheit:", average_fahrenheit)

# ---------------- Task 2 ----------------
scores = np.array([85, 90, 78, 92, 88, 76, 95, 82, 89, 91, 87, 84])

print("\nShape:", scores.shape)
print("Total elements:", scores.size)
print("Highest score:", np.max(scores))
print("Lowest score:", np.min(scores))

range_value = np.max(scores) - np.min(scores)
print("Range:", range_value)

# ---------------- Task 3 ----------------
np_array = np.arange(1, 50001)
py_list = list(range(1, 50001))

start = time.time()
np_sum = np.sum(np_array)
np_time = time.time() - start

start = time.time()
py_sum = sum(py_list)
py_time = time.time() - start

print("\nNumPy sum:", np_sum)
print("Python sum:", py_sum)
print("NumPy time:", round(np_time, 4), "seconds")
print("Python time:", round(py_time, 4), "seconds")
speed = round(py_time / np_time, 2)
print(f"NumPy is {speed}x faster")