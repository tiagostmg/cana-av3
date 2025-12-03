from bubble_sort import bubbleSort
from tim_sort import timsort
from selection_sort_greedy import selection_sort_greedy
from merge_sort_dp import merge_sort_dp
import time

def generateRandomArray(size, max_val):
  import random
  return [random.randint(0, max_val) for _ in range(size)]

methods_results = {
  "bubbleSort": {},
  "selection_sort_greedy": {},
  "timsort": {},
  # "merge_sort_dp": {}
}

for size in [100, 1000, 5000, 10000, 15000]:
  array = generateRandomArray(size, 100)
  before = time.time()
  bubbleSort(array)
  after = time.time()
  methods_results["bubbleSort"][size] = "{:.6f}".format(after - before)

  array = generateRandomArray(size, 100)
  before = time.time()
  selection_sort_greedy(array)
  after = time.time()
  methods_results["selection_sort_greedy"][size] = "{:.6f}".format(after - before)

  array = generateRandomArray(size, 100)
  before = time.time()
  timsort(array)
  after = time.time()
  methods_results["timsort"][size] = "{:.6f}".format(after - before)

  # array = generateRandomArray(size, 100)
  # before = time.time()
  # merge_sort_dp(array)
  # after = time.time()
  # methods_results["merge_sort_dp"][size] = "{:.6f}".format(after - before)

print(methods_results)


import matplotlib.pyplot as plt

plt.figure(figsize=(10, 6))

for method, results in methods_results.items():
  sizes = [int(s) for s in results.keys()]
  times = [float(t) for t in results.values()]
  plt.plot(sizes, times, marker='o', label=method)

plt.xlabel("Array Size")
plt.ylabel("Execution Time (seconds)")
plt.title("Sorting Algorithm Performance Comparison")
plt.legend()
plt.grid(True)
plt.savefig("sorting_performance.jpg")
