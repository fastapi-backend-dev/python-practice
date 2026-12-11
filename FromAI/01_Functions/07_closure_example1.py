# def make_tax_calculator(tax_rate: float):
#     def calculate_tax(amount: float) -> float:
#         return round(amount * tax_rate, 2)
#     return calculate_tax

# t1 = make_tax_calculator(0.24)
# t2 = make_tax_calculator(0.15)

# print(t1(525))
# print(t2(525))


# Quick Exercise 6
# Write a closure factory make_min_length_validator(min_len: int)
# that returns a function validate(text: str) -> bool
# checking whether len(text.strip()) >= min_len.
def make_min_length_validator(min_len: int):
    def validate(text: str) -> bool:
        return len(text.strip()) >= min_len
    return validate

length1 = make_min_length_validator(7)
# length2 = make_min_length_validator(12)

print(length1("     krish   "))
print(length1("             krish jang      "))
