# Convert lowercase vowels in string to uppercase
def vowel_to_uppercase(s):
    vowels="aeiou"
    result=""
    for char in s:
        if char in vowels:
            result+=char.upper()
        else:
            result+=char
    return result
char="hello world"
result=vowel_to_uppercase(char)
print(result)
