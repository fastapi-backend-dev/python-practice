def remove_duplicates(nums: list[int]) -> list[int]:
    unique_nums = []
    for num in nums:
        if num not in unique_nums:
            unique_nums.append(num)
    return unique_nums


print(remove_duplicates([3, 7, 3, 2, 7, 9, 2, 7, 4, 5, 2, 5, 7]))
