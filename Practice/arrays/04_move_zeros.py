def move_zeros(numbers: list[int]) -> list[int]:
    new_list = []
    for i in range(len(numbers)):
        if numbers[i] != 0:
            new_list.append(numbers[i])

    diff = len(numbers) - len(new_list)
    for _ in range(diff):
        new_list.append(0)

    return new_list


print(move_zeros([2, 0, 0, 9, 7, 0, 4, 5, 0, 0, 3, 1, 0]))
