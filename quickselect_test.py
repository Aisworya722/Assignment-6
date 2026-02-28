import random
import time

# ---------- QUICKSELECT ----------
def quickselect(arr, k):
    if not arr:
        raise ValueError("arr is empty")
    if k < 1 or k > len(arr):
        raise ValueError("k out of range")

    pivot = random.choice(arr)

    left = [x for x in arr if x < pivot]
    equal = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    if k <= len(left):
        return quickselect(left, k)
    elif k <= len(left) + len(equal):
        return pivot
    else:
        return quickselect(right, k - len(left) - len(equal))


# ---------- MEDIAN OF FIVE ----------
def median_of_five(group):
    group = sorted(group)
    return group[len(group)//2]
def chunked(lst, size):
    return [lst[i:i+size] for i in range(0, len(lst), size)]
print("chunk test =", chunked([1,2,3,4,5,6,7,8,9], 5))
def median_of_medians(arr):
    # If the list is small, just sort and take the middle
    if len(arr) <= 5:
        arr = sorted(arr)
        return arr[len(arr)//2]

    # 1) split into groups of 5
    groups = chunked(arr, 5)

    # 2) find median of each group
    medians = [median_of_five(g) for g in groups]

    # 3) recursively find the median of those medians
    return median_of_medians(medians) 
def deterministic_select(arr, k):
    if not arr:
        raise ValueError("arr is empty")
    if k < 1 or k > len(arr):
        raise ValueError("k out of range")

    pivot = median_of_medians(arr)

    left = [x for x in arr if x < pivot]
    equal = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    if k <= len(left):
        return deterministic_select(left, k)
    elif k <= len(left) + len(equal):
        return pivot
    else:
        return deterministic_select(right, k - len(left) - len(equal))
# ---------- TEST CODE ----------
arr = [7, 2, 9, 4, 1]
k = 3

result = quickselect(arr, k)

print("Array:", arr)
print("k =", k)
print("k-th smallest =", result)

# correctness check
sorted_answer = sorted(arr)[k-1]
print("sorted check =", sorted_answer)

# median test
print("median test =", median_of_five([9, 1, 7, 3, 5]))
print("chunk test =", chunked([1,2,3,4,5,6,7,8,9], 5))
print("deterministic =", deterministic_select(arr, k))
# --- TIMING TEST ---

big_arr = list(range(1, 10001))  # 1..10000
k_big = 5000

start = time.time()
quickselect(big_arr, k_big)
end = time.time()
print("quickselect time =", end - start)

start = time.time()
deterministic_select(big_arr, k_big)
end = time.time()
print("deterministic time =", end - start)
def run_timing_experiments():
    sizes = [1000, 5000, 10000, 20000]  # you can add more later
    trials = 3  # run each test a few times and average

    def time_one(func, arr, k):
        start = time.perf_counter()
        func(arr, k)
        end = time.perf_counter()
        return end - start

    for n in sizes:
        k = n // 2  # median-ish

        # Make 3 types of arrays
        random_arr = [random.randint(1, n) for _ in range(n)]
        sorted_arr = list(range(n))
        reverse_arr = list(range(n, 0, -1))

        cases = [
            ("random", random_arr),
            ("sorted", sorted_arr),
            ("reverse", reverse_arr),
        ]

        print("\n===== n =", n, "k =", k, "=====")
        for name, arr in cases:
            # average over trials
            q_times = []
            d_times = []

            for _ in range(trials):
                q_times.append(time_one(quickselect, arr, k))
                d_times.append(time_one(deterministic_select, arr, k))

            q_avg = sum(q_times) / trials
            d_avg = sum(d_times) / trials

            print(f"{name:7s} | quickselect={q_avg:.6f}s | deterministic={d_avg:.6f}s")


run_timing_experiments()