def px3(arr, n):
    """Selection sort on list arr of length n in ascending order.

    Prints each step as the minimum element from the unsorted suffix is placed.
    """
    print("=" * 60)
    print("TASK 2 - SELECTION SORT")
    print("Function: px3(arr, n)")
    print("=" * 60)
    print("Input unsorted array:")
    print(f"  {arr}")
    print(f"Length (n): {n}")

    for step in range(n - 1):
        min_idx = step

        for j in range(step + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j

        print(f"\n--- Step {step + 1} ---")
        print(f"  Search range  : index {step} to {n - 1}")
        print(f"  Smallest value: {arr[min_idx]} at index {min_idx}")

        if min_idx != step:
            print(f"  Action        : Swap {arr[step]} (index {step}) with {arr[min_idx]} (index {min_idx})")
            arr[step], arr[min_idx] = arr[min_idx], arr[step]
        else:
            print(f"  Action        : {arr[step]} is already in position; no swap needed")

        print(f"  Array now     : {arr}")

    print("\n--- Sorting Finished ---")
    print(f"  Sorted array  : {arr}")
    print("=" * 60)
    print("SELECTION SORT COMPLETED")
    print("=" * 60)
    return arr


if __name__ == "__main__":
    unsorted_sequence = [5, 2, 8, 1, 7, 3, 6, 9, 4, 10]

    px3(unsorted_sequence, len(unsorted_sequence))
    print("=" * 60)
    print("Name: Md Showrov Ahmed")
    print("Student ID: 2442130241")
    print("=" * 60)