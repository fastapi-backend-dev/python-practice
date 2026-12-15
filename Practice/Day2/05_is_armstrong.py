def is_armstrong(number):
    if not  isinstance(number, int):
        raise TypeError("You must provide an integer")
    elif number < 0:
        raise ValueError("Number must be greater than or equal to zero")
    else:
        temp = number
        result = 0
        while temp  > 0:
            last_digit = temp % 10
            cube = last_digit ** 3
            result = result + cube
            temp //= 10
    return result == number


nums = [153, "xyzw", 876]
for num in nums:
    try:
        print(f"{num} is an armstrong number" if is_armstrong(num) else f"{num} is not an armstrong number")
    except Exception as e:
        print(f"Error: {e}")
