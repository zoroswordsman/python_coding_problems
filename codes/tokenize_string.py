# Implement a basic string token
def tokenize_string(s):
    tokens=[]
    word=""
    for char in s:
        if char=="":
            if word:
                tokens.append(word)
                word=""
        else:
            word+=char
    if word:
        tokens.append(word)
    return tokens

v=tokenize_string("This is a test string")
print(v)