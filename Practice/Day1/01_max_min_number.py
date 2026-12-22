def find_min_max_number_brute(arr):
    if not arr:
        return None, None
    sorted_arr = sorted(arr)
    return sorted_arr[0], sorted_arr[-1]


def find_min_max_number_optimal(arr):
    if not arr:
        return None, None
    min_val = max_val = arr[0]
    for num in arr[1:]:
        min_val = min(min_val, num)
        max_val = max(max_val, num)
    return min_val, max_val


for fn in (find_min_max_number_brute, find_min_max_number_optimal):
    assert fn([]) == (None, None)
    assert fn([5]) == (5, 5)
    assert fn([4, 4, 4]) == (4, 4)
    assert fn([3, 8, 9, 1, 7, 0, 10]) == (0, 10)
    assert fn([-7, -3, -9, -2]) == (-9, -2)
    assert fn([3.25, 9.4, 0.25, 0.4, 4.7]) == (0.25, 9.4)

print("All test cases passed!!")
