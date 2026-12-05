def get_middle(s):
    t= len(s)
    if t%2==0:
        return s[int(((len(s)/2)-1)):int((((len(s)/2)-1)+2))]
    else:
        return s[int(((len(s)+1)/2)-1)]