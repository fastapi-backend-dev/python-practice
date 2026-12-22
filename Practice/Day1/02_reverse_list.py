def reverse_brute(arr):
    # Time complexity: O(n)
    # Space Complexity: O(n)
    temp = [arr[i] for i in range(len(arr)-1, -1, -1)]
    for i in range(len(arr)):
        arr[i] = temp[i]
    return arr


def reverse_optimal(arr):
    # Time complexity: O(n)
    # Space Complexity: O(1)
    left, right = 0, len(arr) - 1
    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1
    return arr


for fn in (reverse_brute, reverse_optimal):
    assert fn([]) == []
    assert fn([5]) == [5]
    assert fn([1, 2, 3, 4]) == [4, 3, 2, 1]
    assert fn([1, 2, 3, 4, 5]) == [5, 4, 3, 2, 1]

print("All test cases passed!!")
