def reverse_a_string(text):
    rev = ""
    for i in range(len(text)-1, -1, -1):
        rev += text[i]
    return rev


print(reverse_a_string("Krishna Jangir - Python Developer"))
