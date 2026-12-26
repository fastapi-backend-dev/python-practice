def is_target_present_in_list(arr, target):
    for num in arr:
        if num == target:
            return True
    return False


assert is_target_present_in_list([], 8) is False
assert is_target_present_in_list([7], 7) is True
assert is_target_present_in_list([7], 0) is False
assert is_target_present_in_list([2, 9, 13, 4, 8, 17, 0], 4) is True
assert is_target_present_in_list([2, 9, 13, 4, 8, 17, 0], 11) is False

print("All test cases passed!!")
