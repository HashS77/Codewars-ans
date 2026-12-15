def printer_error(s):
    alphabets = "abcdefghijklm"
    count = 0
    total=0
    for i in s:
        total+=1
        if i not in alphabets:
            count+=1
    return f"{count}/{total}"