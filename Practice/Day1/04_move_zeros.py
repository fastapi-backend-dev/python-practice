def moves_zeros_brute(arr):
    # Time Complexity: O(n)
    # Space Complexity: O(n)
    new_arr = [num for num in arr if num != 0]
    for _ in range(len(new_arr), len(arr)):
        new_arr.append(0)
    return new_arr


def move_zeros_optimal(arr):
    # Time Complexity: O(n)
    # Space Complexity: O(1)
    left = 0
    for right in range(len(arr)):
        if arr[right] != 0:
            arr[left], arr[right] = arr[right], arr[left]
            left += 1
    return arr


for fn in (moves_zeros_brute, move_zeros_optimal):
    assert fn([]) == []
    assert fn([5]) == [5]
    assert fn([1, 2, 2, 4]) == [1, 2, 2, 4]
    assert fn([1, 2, 0, 3, 0, 0, 2]) == [1, 2, 3, 2, 0, 0, 0]
    assert fn([0, 4, 3, 0, 0, 1, 0]) == [4, 3, 1, 0, 0, 0, 0]

print("All test cases passed!!")
