# Count occurrence of each character in a string
def count_characters(s):
    char_count = {}
    for char in s:
        if char in char_count:
            char_count[char] += 1
        else:
            char_count[char] = 1
    return char_count

text="hello world"
result = count_characters(text)
for char, count in result.items():
    print(f"'{char}': {count}")