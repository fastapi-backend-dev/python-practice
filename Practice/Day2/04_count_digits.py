def count_digits(number):
    if not isinstance(number, int):
        raise TypeError("You must provide an integer")
    else:
        temp = abs(number)
        count = 0
        while temp  > 0:
            _ = temp % 10
            count += 1
            temp //= 10
    return f"Number = {number}; Total digits count: {count}"


nums = [-234, 565, "abc", 12345, -767]
for num in nums:
    try:
        print(count_digits(num))
    except Exception as e:
        print(f"Error: {e}")
