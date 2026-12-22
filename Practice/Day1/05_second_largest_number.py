def find_second_largest_number_brute(arr):
    # Time Complexity: O(nlogn)
    # Space Complexity: O(n)
    arr_sorted = sorted(set(arr))

    if len(arr_sorted) < 2:
        return None
    
    return arr_sorted[-2]


def find_second_largest_number_optimal(arr):
    # Time Complexity: O(n)
    # Space Complexity: O(1)
    first = second = float("-inf")
    for num in arr:
        if num > first:
            second = first
            first = num
        elif first > num > second:
            second = num

    return second if second != float("-inf") else None


for fn in (find_second_largest_number_brute, find_second_largest_number_optimal):
    assert fn([]) == None
    assert fn([5]) == None
    assert fn([2, 2, 2]) == None
    assert fn([21, 32, 45, 31, 54, 52]) == 52
    assert fn([2, 6, 3, 6, 9, 4, 3, 5, 9]) == 6

print("All test cases passed!!")
