def solution(s):
    result = ""
    for i in s:
        if i.isupper():
            i=" "+i
        else:
            i=i
        result +=i
    return result