from collections import Counter, defaultdict

# Q6
# List Deduplication & Sorting: Given a list of integers with duplicates (e.g., [4, 2, 7, 2, 9, 4, 1]),
# create a new list that keeps only the first occurrence of each number (preserving order), then sort the final list in descending order.
# nums = [4, 2, 7, 2, 9, 4, 1]
# new_nums = []
# for num in nums:
#     if num not in new_nums:
#         new_nums.append(num)
# print(new_nums)
# new_nums.sort(reverse=True)
# print(new_nums)

# Q7
# Bytearray In-Place Edit: Convert the string "code_2026" into a bytearray, change the digit '2' at index 5 to '3'
# (using ord('3')), and decode it back into a standard string.
# my_str = "code_2026"
# bytearray_obj = bytearray(my_str, encoding="utf-8")
# bytearray.replace('2', ord('3'))
# new_str = bytearray_obj.decode(encoding="utf-8")
# print(new_str)

# Q8
# Boolean & Numeric Expression: Given three integers x, y, and z, write a single boolean expression (no if statements)
# that evaluates to True only when x is divisible by 5, y is strictly greater than z, and x != 0.
# x, y, z = 15, 12, 6
# print((x % 5 == 0) and (y > z) and (x != 0))

# Q9
# Word Frequency with collections.Counter: Given a paragraph string, normalize it to lowercase, split it into words,
# and use collections.Counter to print the top 3 most frequent words.
# para = "A man is man when he is not meet by a woman or he will be her crush forever and he should help every other woman forever and  he is loyal"
# para = para.lower()
# words = para.split()
# word_freq = Counter(words)
# print(word_freq.most_common(3))

# Q10
# Grouping Data with collections.defaultdict: Given a list of (department, employee_name) tuples, group all employee names
# under their respective department keys using collections.defaultdict(list) and print the resulting dictionary.
records = [("D1", "E1"), ("D2", "E2"), ("D1", "E3"), ("D3", "E4"), ("D1", "E5"), ("D2", "E6"), ("D2", "E7")]
groups = defaultdict(list)
for dept, emp in records:
    groups[dept].append(emp)
print(groups)
