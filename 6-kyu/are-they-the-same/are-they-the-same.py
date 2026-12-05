def comp(array1, array2):
    arr=[]
    if array1 is None or array2 is None:
        return False
    for i in array1:
        arr.append(i**2)
    return sorted(arr) == sorted(array2)
        
    