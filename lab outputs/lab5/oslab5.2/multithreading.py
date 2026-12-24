import threading
import time

N = 10000000
results = [0, 0, 0, 0]

# Function to calculate sum of squares
def compute(start, end):
    total = 0
    for i in range(start, end):
        total += i * i
    return total

# Single-threaded execution
start_time = time.perf_counter()

single_result = compute(1, N + 1)

single_time = time.perf_counter() - start_time

# Function for each thread
def worker(start, end, index):
    results[index] = compute(start, end)

# Multithreaded execution
start_time = time.perf_counter()

threads = []
part = N // 4

# Create and start four threads
for i in range(4):
    t = threading.Thread(
        target=worker,
        args=(i * part + 1, (i + 1) * part + 1, i)
    )
    threads.append(t)
    t.start()

# Wait for all threads to complete
for t in threads:
    t.join()

multi_result = sum(results)

multi_time = time.perf_counter() - start_time

# Display results
print("Single-threaded Result:", single_result)
print("Single-threaded Time:", round(single_time, 4), "seconds")

print("\nMultithreaded Result:", multi_result)
print("Multithreaded Time:", round(multi_time, 4), "seconds")

# Compare execution times
if multi_time < single_time:
    print("\nMultithreaded execution is faster.")
elif single_time < multi_time:
    print("\nSingle-threaded execution is faster.")
else:
    print("\nBoth execution times are equal.")
