def _partition_with_trace(arr, low, high, step_tracker):
    """Partition arr[low..high] around arr[high] and print the step trace."""
    pivot = arr[high]
    store_idx = low - 1

    for scan_idx in range(low, high):
        if arr[scan_idx] <= pivot:
            store_idx += 1
            arr[store_idx], arr[scan_idx] = arr[scan_idx], arr[store_idx]

    pivot_pos = store_idx + 1
    arr[pivot_pos], arr[high] = arr[high], arr[pivot_pos]

    step_tracker[0] += 1
    print(f"\n--- Step {step_tracker[0]} ---")
    print(f"  Partition range : [{low} .. {high}]")
    print(f"  Pivot value     : {pivot}")
    print(f"  Pivot index     : {pivot_pos}")
    print(f"  Array now       : {arr}")

    return pivot_pos


def _quicksort_recursive(arr, low, high, step_tracker):
    """Recursively sort arr[low..high] in place."""
    if low >= high:
        return

    pivot_pos = _partition_with_trace(arr, low, high, step_tracker)
    _quicksort_recursive(arr, low, pivot_pos - 1, step_tracker)
    _quicksort_recursive(arr, pivot_pos + 1, high, step_tracker)


def px4(arr, n):
    """Quick sort on list arr of length n in ascending order."""
    print("=" * 60)
    print("TASK 2 - QUICK SORT")
    print("Function: px4(arr, n)")
    print("=" * 60)
    print("Input unsorted array:")
    print(f"  {arr}")
    print(f"Length (n): {n}")

    step_tracker = [0]
    _quicksort_recursive(arr, 0, n - 1, step_tracker)

    print("\n--- Sorting Finished ---")
    print(f"  Sorted array  : {arr}")
    print("=" * 60)
    print("QUICK SORT COMPLETED")
    print("=" * 60)
    return arr


if __name__ == "__main__":
    unsorted_sequence = [5, 2, 8, 1, 7, 3, 6, 9, 4, 10]

    px4(unsorted_sequence, len(unsorted_sequence))
    print("=" * 60)
    print("Name: Md Showrov Ahmed")
    print("Student ID: 2442130241")
    print("=" * 60)