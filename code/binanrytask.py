def efcz(arr, n, e):
    """Binary search for target e in sorted array arr of length n.

    Returns the index of e if found, or 0 if not found.
    """
    low = 0
    high = n - 1
    step = 1

    print("=" * 60)
    print("TASK 1 - BINARY SEARCH")
    print("Function: efcz(arr, n, e)")
    print("=" * 60)
    print("Input sorted array:")
    print(f"  {arr}")
    print(f"Length (n): {n} | Target (e): {e}")

    while low <= high:
        mid = (low + high) // 2
        candidate = arr[mid]

        print(f"\n--- Step {step} ---")
        print(f"  Search bounds : [{low} .. {high}]")
        print(f"  Mid index     : {mid}")
        print(f"  Mid element   : {candidate}")

        if candidate == e:
            print(f"  Check         : {candidate} == {e} (True)")
            print(f"  Status        : Found {e} at index {mid}")
            print("=" * 60)
            print("BINARY SEARCH COMPLETED")
            print("=" * 60)
            return mid
        elif candidate < e:
            print(f"  Check         : {candidate} < {e} (True)")
            low = mid + 1
            print(f"  Action        : Move to right half -> new low = {low}")
        else:
            print(f"  Check         : {candidate} > {e} (True)")
            high = mid - 1
            print(f"  Action        : Move to left half -> new high = {high}")

        step += 1

    print("\n--- Search Exhausted ---")
    print(f"  Target {e} is not present in the array.")
    print("=" * 60)
    print("BINARY SEARCH COMPLETED")
    print("=" * 60)
    return 0


if __name__ == "__main__":
    sorted_sequence = [1, 2, 4, 7, 19, 35, 69, 74, 110]
    target_value = 4

    efcz(sorted_sequence, len(sorted_sequence), target_value)
    print("=" * 60)
    print("Name: Md Showrov Ahmed")
    print("Student ID: 2442130241")
    print("=" * 60)