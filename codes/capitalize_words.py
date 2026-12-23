# Capitilize first letter of every word in a string
def capitalize_words(s):
    result=""
    words=s.split(" ")
    for word in words:
        if word:
            result+=word[0].upper()+word[1:]+" "
        else:
            result+=" "
    return result.strip()

v=capitalize_words("hello world")
print(v)
    