# Remove all repeated characters from a string
def remove_repeated_characters(s):
    result=""
    for char in s:
        if char not in result:
            result+=char
    return result

text="programming"
print(f"Original string: '{text}'")
result = remove_repeated_characters(text)
print(f"String after removing repeated characters: '{result}'")

