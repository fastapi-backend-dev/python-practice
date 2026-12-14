def is_positive_negative_zero_check(number):
    if not isinstance(number,(int, float)):
        raise TypeError(f"{number} is not a valid nummber...")
    else:
        if number > 0:
            print(f"{number} is Positive")
        elif number < 0:
            print(f"{number} is Negative")
        else:
            print("Zero")


nums = [21.89, "abc", 0, -2]
for num in nums:
    try:
        is_positive_negative_zero_check(num)
    except TypeError as e:
        print(f"Error: {e}")
