# Q1
# String Slicing & Case Formatting:
# Given a string like "python_interview_prep", replace underscores with spaces using string methods, extract the word "interview" using slicing,
# and print it in uppercase along with its UTF-8 .encode() output.
# my_str = "python_interview_prep"
# new_str = my_str.replace("_", " ")
# sliced = new_str[7:16]
# print(sliced.upper())
# print(sliced.encode(encoding="utf-8"))

# Q2
# Mutable vs. Immutable Identity Check: Create a list [10, 20, 30] and a tuple (10, 20, 30).
# Append 40 to the list and concatenate (40,) to the tuple. Print the id() of both variables before and after the changes to observe
# which object mutated in place.
# l1 = [10, 20, 30]
# t1 = (10, 20, 30)
# print(f"l1 id before: {id(l1)}")
# print(f"t1 id before: {id(t1)}")
# l1.append(40)
# t1 += (40,)
# print(f"l1 id after: {id(l1)}")
# print(f"t1 id after: {id(t1)}")

# Q3
# Set Operations for Common & Unique Items: Given two lists of student IDs (batch_a and batch_b), convert them into sets to print:
#     (a) students enrolled in both batches, (b) students only in batch_a, and (c) an immutable frozenset of all unique students.
# batch_a = [1, 2, 3, 4, 5]
# batch_b = [4, 5, 6, 7, 8]
# batch_a_set = set(batch_a)
# batch_b_set = set(batch_b)
# print(f"Enrolled in both: {batch_a_set & batch_b_set}")
# print(f"Enrolled in only batch b: {batch_b_set - batch_a_set}")
# print(frozenset(batch_a_set | batch_b_set))

# Q4
# Dictionary Merging & Safe Defaults: Given two dictionaries representing store stock (store_1 and store_2), update store_1 with store_2
# (summing counts for shared keys), and safely print the stock of "charger" using .get() so it returns 0 if absent.
# d1 = {"A": 12, "B": 20}
# d2 = {"B": 15, "C": 31}
# for k in d2:
#     d1[k] = d1.get(k, 0) + d2.get(k, 0)
# print(d1)

# Q5
# Tuple Unpacking & Membership: Given a tuple record = ("Rohan", 88, 92, 79), unpack the student's name into name and the remaining scores into
# a list scores using * unpacking. Check if 100 is in scores and print the average score.
# records = ("Rohan", 82, 92, 79)
# name,*marks = records
# print(100 in marks)
# print(sum(marks) / len(marks))
