def find_longest_word(sequence: str):
    words = sequence.split(", ")
    word_length_pair = [(word, len(word)) for word in words]
    longest_word = sorted(word_length_pair, key=lambda x: x[1], reverse=True)[0][0]
    return longest_word


seq = input("Please enter sequence of words separated by comma and space (eg. apple, banana, orange): ")
result = find_longest_word(seq)
print(result)
