def count_vcds(text: str):
    vowels = "aeiou"
    consonants = "bcdfghjklmnpqrstvwxyz"
    digits = "0123456789"
    v_counts = c_counts = d_counts = s_counts = 0

    for ch in text.lower():
        if ch in vowels:
            v_counts += 1
        elif ch in consonants:
            c_counts += 1
        elif ch in digits:
            d_counts += 1
        elif ch == " ":
            s_counts += 1

    return v_counts, c_counts, d_counts, s_counts


print(count_vcds("A man that loves his family is great man and he should get 100 out of 100 points for that"))
