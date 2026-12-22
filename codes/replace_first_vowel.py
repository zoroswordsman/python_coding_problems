# replace first vowel in a string with  "_"
def replace_first_vowel(s):
    result=""
    replaced=False
    for char in s:
        if not replaced and char.lower() in "aeiou":
            result+="_"
            replaced=True
        else:
            result+=char
    return result

sol=replace_first_vowel("hello world")
print(sol)  # Output: h_llo world