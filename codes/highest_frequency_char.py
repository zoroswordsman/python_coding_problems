# Find highest frequency character in a string
def highest_frequency_char(s):
    feq={}
    for char in s:
        if char in feq:
            feq[char]+=1
        else:
            feq[char]=1

    max_freq=0
    max_char=''
    for char in feq:
        if feq[char]>max_freq:
            max_freq=feq[char]
            max_char=char
    return max_char

result = highest_frequency_char("hello world")
print(f"The highest frequency character is: '{result}'")


