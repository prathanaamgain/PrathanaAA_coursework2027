
import random
import time
from concurrent.futures import ThreadPoolExecutor
# Sequential Merge Sort
def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


# Merge two sorted lists
def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result
# Sort one chunk using Merge Sort
def sort_chunk(chunk):
    return merge_sort(chunk)
# Parallel Merge Sort using threads
def parallel_merge_sort(arr, thread_count):
    if len(arr) <= 1:
        return arr
    chunk_size = (len(arr) + thread_count - 1) // thread_count
    chunks = [
        arr[i:i + chunk_size]
        for i in range(0, len(arr), chunk_size)
    ]
    with ThreadPoolExecutor(max_workers=thread_count) as executor:
        sorted_chunks = list(executor.map(sort_chunk, chunks))
    # Merge the sorted chunks
    while len(sorted_chunks) > 1:
        merged_chunks = []

        for i in range(0, len(sorted_chunks), 2):
            if i + 1 < len(sorted_chunks):
                merged_chunks.append(
                    merge(sorted_chunks[i], sorted_chunks[i + 1])
                )
            else:
                merged_chunks.append(sorted_chunks[i])
        sorted_chunks = merged_chunks
    return sorted_chunks[0]
data = [random.randint(1, 1000000) for _ in range(100000)]
start = time.perf_counter()
sequential_result = merge_sort(data.copy())
sequential_time = time.perf_counter() - start

print("Sequential Merge Sort")
print("Runtime:", round(sequential_time, 4), "seconds")

print("\nParallel Merge Sort")

for thread_count in [1, 2, 4, 8]:
    start = time.perf_counter()

    parallel_result = parallel_merge_sort(data.copy(), thread_count)

    parallel_time = time.perf_counter() - start
    speedup = sequential_time / parallel_time
    print("\nThreads:", thread_count)
    print("Runtime:", round(parallel_time, 4), "seconds")
    print("Speedup:", round(speedup, 2), "x")
    print("Correctly Sorted:", parallel_result == sequential_result)
