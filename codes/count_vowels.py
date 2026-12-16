# Count number of vowels in a string
def count_vowels(string):
    vowels="aeiouAEIOU"
    count=0
    for char in string:
        if char in vowels:
            count+=1
    return count

text="hello world"
result=count_vowels(text)
print(result)
