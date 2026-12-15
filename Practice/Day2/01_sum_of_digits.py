def sum_of_digits(number):
    if not  isinstance(number, int):
        raise TypeError("You must provide an integer")
    else:
        temp = abs(number)
        total = 0
        while temp  > 0:
            last_digit = temp % 10
            total += last_digit
            temp //= 10
        return f"Number: {number}; Sum of digit: {total}"


nums = [-234, 565, "abc", 12345]
for num in nums:
    try:
        print(sum_of_digits(num))
    except Exception as e:
        print(f"Error: {e}")
