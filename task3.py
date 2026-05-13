import timeit
import random


def merge_sort(arr):
    """Sort array using merge sort algorithm."""
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge_two_sorted_halves(left, right)


def merge_two_sorted_halves(left, right):
    """Merge two sorted arrays into one."""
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


def insertion_sort(arr):
    """Sort array using insertion sort algorithm."""
    arr = arr.copy()
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


def measure_sorting_time(sort_func, data, number=3):
    """Measure average execution time of a sorting function."""
    timer = timeit.Timer(lambda: sort_func(data))
    total_time = timer.timeit(number=number)
    return total_time / number


def generate_test_datasets(size):
    """Generate different types of datasets for testing."""
    random_data = [random.randint(0, size) for _ in range(size)]
    sorted_data = list(range(size))
    reverse_data = list(range(size, 0, -1))
    return {
        "random": random_data,
        "sorted": sorted_data,
        "reverse": reverse_data,
    }


def run_sorting_comparison():
    """Run benchmarks for all sorting algorithms and print results as a table."""
    sizes = [100, 1_000, 5_000, 10_000]

    algorithms = {
        "Merge Sort": merge_sort,
        "Insertion Sort": insertion_sort,
        "Timsort (sorted)": sorted,
    }

    print(f"{'Size':<10} {'Dataset':<10} {'Merge Sort':<18} {'Insertion Sort':<18} {'Timsort':<18}")
    print("-" * 74)

    for size in sizes:
        datasets = generate_test_datasets(size)
        for dataset_name, data in datasets.items():
            row = f"{size:<10} {dataset_name:<10}"
            for algo_name, algo_func in algorithms.items():
                # Skip insertion sort for large datasets (too slow)
                if algo_name == "Insertion Sort" and size > 5_000:
                    row += f"{'N/A':<18}"
                    continue
                time_taken = measure_sorting_time(algo_func, data)
                row += f"{time_taken:<18.6f}"
            print(row)
        print()


if __name__ == "__main__":
    run_sorting_comparison()
