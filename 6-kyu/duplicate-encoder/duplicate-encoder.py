def duplicate_encode(word):
    word=word.lower()
    result=''
    for i in word:
        num = word.count(i)
        if num>1:
            result+=")"
        else:
            result+="("
    return result