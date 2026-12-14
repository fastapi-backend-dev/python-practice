def is_leap_year(year):
    if not isinstance(year, int):
        raise TypeError(f"{year} is not a valid year")
    elif year < 0:
        raise ValueError(f"{year} must not be zero")
    else:
        if year % 4 == 0:
            if year % 100 == 0:
                if year % 400 == 0:
                    print(f"{year} is a leap year")
                else:
                    print(f"{year} is not a leap year")
            else:
                print(f"{year} is a leap year")
        else:
            print(f"{year} is not a leap year")


years = [2004, 2100, "abc", 0, -400, 2040]
for year in years:
    try:
        is_leap_year(year)
    except Exception as e:
        print(f"Error: {e}")
 