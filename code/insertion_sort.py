def px1(arr, n):
    """Insertion sort on list arr of length n in ascending order.

    Prints each step as each element is inserted into the sorted left portion.
    """
    print("=" * 60)
    print("TASK 2 - INSERTION SORT")
    print("Function: px1(arr, n)")
    print("=" * 60)
    print("Input unsorted array:")
    print(f"  {arr}")
    print(f"Length (n): {n}")

    for step in range(1, n):
        current_key = arr[step]
        pos = step - 1
        shifted = 0

        print(f"\n--- Step {step} ---")
        print(f"  Selected key  : {current_key} (from index {step})")
        print(f"  Sorted prefix : {arr[:step]}")

        while pos >= 0 and arr[pos] > current_key:
            arr[pos + 1] = arr[pos]
            pos -= 1
            shifted += 1

        insert_pos = pos + 1
        arr[insert_pos] = current_key

        print(f"  Shifted count : {shifted}")
        print(f"  Inserted at   : index {insert_pos}")
        print(f"  Array now     : {arr}")

    print("\n--- Sorting Finished ---")
    print(f"  Sorted array  : {arr}")
    print("=" * 60)
    print("SORTING COMPLETED")
    print("=" * 60)
    return arr


if __name__ == "__main__":
    unsorted_sequence = [5, 2, 8, 1, 7, 3, 6, 9, 4, 10]

    px1(unsorted_sequence, len(unsorted_sequence))
    print("=" * 60)
    print("Name: Md Showrov Ahmed")
    print("Student ID: 2442130241")
    print("=" * 60)