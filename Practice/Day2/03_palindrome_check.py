def is_palidrome(number):
    if not  isinstance(number, int):
        raise TypeError("You must provide an integer")
    else:
        temp = abs(number)
        reverse = 0
        while temp  > 0:
            last_digit = temp % 10
            reverse = reverse * 10 + last_digit
            temp //= 10

    result = reverse if number > 0 else -1 * reverse
    return result == number


nums = [-234, 565, "abc", 12345, -767]
for num in nums:
    try:
        print(f"{num} is palindrome" if is_palidrome(num) else f"{num} is not palindrome")
    except Exception as e:
        print(f"Error: {e}")
