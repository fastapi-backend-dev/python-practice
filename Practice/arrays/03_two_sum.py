def two_sum(numbers: list[int], target: int) -> list[int] | int:
    for i in range(len(numbers)):
        required_number = target - numbers[i]
        for j in range(i+1, len(numbers)):
            if required_number == numbers[j]:
                return [i, j]
    return -1


print(two_sum([21, 42, 56, 31, 51, 38], 77))
print(two_sum([21, 42, 56, 31, 51, 38], 102))
