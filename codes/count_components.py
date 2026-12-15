# Count alphabets, digits & special characters in a string
def count_components(string):
    alpha=digit=special=0
    for char in string:
        if char.isalpha():
            alpha+=1
        elif char.isdigit():
            digit+=1
        else:
            special+=1
    return alpha, digit, special

test_string = "Hello World! 123"
alpha,digit,special = count_components(test_string)
print("Alphabets:", alpha)
print("Digits:", digit)
print("Special Characters:", special)


