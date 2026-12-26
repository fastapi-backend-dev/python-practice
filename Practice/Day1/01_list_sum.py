def sum_of_list(arr):
    # Time Complexity: O(n)
    # Space Compleity: O(1)
    total = 0
    for num in arr:
        total += num
    return total


assert sum_of_list([]) == 0
assert sum_of_list([8]) == 8
assert sum_of_list([-4, -3, 9, 2, -8]) == -4
assert sum_of_list([0, 0, 0]) == 0
assert round(sum_of_list(([2.45, -0.3, -1.25, 6.4])), 1) == 7.3

print("All test cases passed!!")
