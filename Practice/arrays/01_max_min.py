def find_maximum_minimum(numbers: list[int]) -> tuple[int, int]:
    min_num = max_num = numbers[0]
    for number in numbers:
        if number > max_num:
            max_num = number
        if number< min_num:
            min_num = number

    return max_num, min_num


print(find_maximum_minimum([12, 65, 32, 87, 15, 9, 7, 39, 56]))
