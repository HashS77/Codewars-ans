def number(lines):
    count = 1
    lst = []
    for i in lines:
        i = f"{count}: {i}"
        count+=1
        lst.append(i)
    return lst