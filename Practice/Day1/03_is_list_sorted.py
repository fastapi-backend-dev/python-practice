def is_list_sorted_brute(arr):
    # Time complexity: O(nlogn)
    # Space Complexity: O(n)
    return arr == sorted(arr)


def is_list_sorted_optimal(arr):
    # Time complexity: O(n)
    # Space Complexity: O(1)
    for i in range(1, len(arr)):
        if arr[i] < arr[i-1]:
            return False
    return True


for fn in (is_list_sorted_brute, is_list_sorted_optimal):
    assert fn([]) is True
    assert fn([5]) is True
    assert fn([1, 2, 2, 4]) is True
    assert fn([1, 2, 3, 2]) is False
    assert fn([-7, -3, -1, 0]) is True

print("All test cases passed!!")
