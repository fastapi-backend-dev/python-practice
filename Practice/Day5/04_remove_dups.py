def remove_duplicates(text):
    unique_list = []
    for ch in text.lower():
        if ch not in unique_list:
            unique_list.append(ch)
    return "".join(unique_list)


print(remove_duplicates("Krishna Jangir"))
