#  Find all non-repeating characters in a string**
def non_repeating(s):
    feq={}
    for char in s:
        if char in feq:
            feq[char]+=1
        else:
            feq[char]=1

    non_repeating=[]
    for char in s:
        if feq[char]==1:
            non_repeating.append(char)
    return non_repeating

text = "geeksforgeeks"
result = non_repeating(text)
print("Non-repeating characters in the string are:", result)
