# remove vowels from string
def remove_vowels(s):
    result=""
    for char in s:
        if char.lower() not in "aeiou":
            result+=char
    return result
print(remove_vowels("Hello World"))  # Output: Hll Wrld
