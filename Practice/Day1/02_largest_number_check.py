def largest_number(n1, n2, n3):
    if n1 > n2 and n1 > n3:
        print(f"{n1} is largest")
    elif n2 > n1 and n2 > n3:
        print(f"{n2} is largest")
    elif n3 > n1 and n3 > n2:
        print(f"{n3} is largest")
    else:
        print("All are equal")


largest_number(21, 43, 56)
largest_number(34, 21, 98)
largest_number(43, 12, 31)
largest_number(21, 56, 21)
largest_number(45, 45, 45)
