def is_palindrome(text: str):
    text = text.strip().lower().replace(" ", "")
    rev = ""
    for i in range(len(text)-1, -1, -1):
        rev += text[i]
    return rev == text


print(is_palindrome("Naman"))
print(is_palindrome("Krishna Jangir"))
print(is_palindrome("No lemon no melon"))
