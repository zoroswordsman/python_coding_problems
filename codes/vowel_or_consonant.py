#  Check if a character is a vowel or consonant
def check_character(char):
    vowels="aeiou"
    if len(char)!=1 or not char.isalpha():
        return "Invalid input. Please enter a single alphabetic character."
    if char.lower() in vowels:
        return f"{char} is a vowel."
    else:
        return f"{char} is a consonant."

character = input("Enter a character: ")
result = check_character(character)
print(result)
