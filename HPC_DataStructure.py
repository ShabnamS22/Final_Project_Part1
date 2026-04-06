# ============================================================
# HPC Optimization Demo: Cache-Friendly
#Comparing Python lists vs Numpy Arrays
# ============================================================

import time
import numpy as np

# ------------------------------------------------------------
# Step 1: Define dataset size (Reduced for reliability)
# ------------------------------------------------------------
# Large values like 10M may freeze or take too long depending on system
N = 2_000_000  # 2 million (safe for most systems)

print("Initializing dataset...")

# Python list (less cache-friendly)
data_list = list(range(N))

# NumPy array (cache-efficient)
data_array = np.arange(N)

print("Dataset ready.\n")


# ------------------------------------------------------------
# Step 2: Naive Implementation 
# ------------------------------------------------------------
def sum_of_squares_list(data):
    total = 0
    for x in data:
        total += x * x
    return total


# ------------------------------------------------------------
# Step 3: Optimized Implementation (NumPy vectorization)
# ------------------------------------------------------------
def sum_of_squares_numpy(data):
    return np.sum(data * data)


# ------------------------------------------------------------
# Step 4: Measure performance (using perf_counter)
# ------------------------------------------------------------

print("Running list-based computation...")

start = time.perf_counter()
result_list = sum_of_squares_list(data_list)
end = time.perf_counter()

list_time = end - start

print("List computation done.\n")


print("Running NumPy-based computation...")

start = time.perf_counter()
result_numpy = sum_of_squares_numpy(data_array)
end = time.perf_counter()

numpy_time = end - start

print("NumPy computation done.\n")


# ------------------------------------------------------------
# Step 5: Display results clearly
# ------------------------------------------------------------

print("=" * 50)
print("RESULTS COMPARISON")
print("=" * 50)

print(f"List Result:   {result_list}")
print(f"NumPy Result:  {result_numpy}")

print("\nExecution Time:")
print("-" * 50)
print(f"List Time:  {list_time:.6f} seconds")
print(f"NumPy Time: {numpy_time:.6f} seconds")

# Avoid division by zero
if numpy_time > 0:
    speedup = list_time / numpy_time
    print("\nPerformance Improvement:")
    print("-" * 50)
    print(f"Speedup: {speedup:.2f}x faster")
else:
    print("\nNumPy execution too fast to measure accurately.")


# ------------------------------------------------------------
# Step 6: Optional Visualization (Graph)
# ------------------------------------------------------------
import matplotlib.pyplot as plt

methods = ['List', 'NumPy']
times = [list_time, numpy_time]

plt.figure()
plt.bar(methods, times)
plt.title("Performance Comparison (List vs NumPy)")
plt.xlabel("Method")
plt.ylabel("Execution Time (seconds)")
plt.show()