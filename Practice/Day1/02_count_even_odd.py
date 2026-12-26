def count_even_odd(arr):
    # Time Complexity: O(n)
    # Space Compleity: O(1)
    even_count = odd_count = 0
    for num in arr:
        if num % 2 == 0:
            even_count += 1
        else:
            odd_count += 1
    return even_count, odd_count


assert count_even_odd([]) == (0, 0)
assert count_even_odd([2, 4, 6]) == (3, 0)
assert count_even_odd([1, 3, 5]) == (0, 3)
assert count_even_odd([2, 9, 13, 4, 8, 17, 0]) == (4, 3)
assert count_even_odd([-4, -3, -9, -11, -8]) == (2, 3)

print("All test cases passed!!")
