def array_diff(a, b):
    a = [x for x in a if x not in b]
    return a