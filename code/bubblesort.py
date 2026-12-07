def px2(arr, n):
    """Bubble sort on list arr of length n in ascending order.

    Prints each pass and stops early if no swaps occur during a pass.
    """
    print("=" * 60)
    print("TASK 2 - BUBBLE SORT")
    print("Function: px2(arr, n)")
    print("=" * 60)
    print("Input unsorted array:")
    print(f"  {arr}")
    print(f"Length (n): {n}")

    for pass_idx in range(n - 1):
        swapped = False
        swap_count = 0
        comparisons = 0

        for j in range(n - 1 - pass_idx):
            comparisons += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
                swap_count += 1

        print(f"\n--- Pass {pass_idx + 1} ---")
        print(f"  Comparisons   : {comparisons}")
        print(f"  Swaps made    : {swap_count}")
        print(f"  Array now     : {arr}")

        if not swapped:
            print("  Status        : No swaps needed; list is already sorted.")
            break

    print("\n--- Sorting Finished ---")
    print(f"  Sorted array  : {arr}")
    print("=" * 60)
    print("BUBBLE SORT COMPLETED")
    print("=" * 60)
    return arr


if __name__ == "__main__":
    unsorted_sequence = [5, 2, 8, 1, 7, 3, 6, 9, 4, 10]

    px2(unsorted_sequence, len(unsorted_sequence))
    print("=" * 60)
    print("Name: Md Showrov Ahmed")
    print("Student ID: 2442130241")
    print("=" * 60)