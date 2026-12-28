def sum_array(arr):
    if not arr or len(arr) < 3:
        return 0
        
    k = max(arr)
    j = min(arr)
    
    arr.remove(k)
    arr.remove(j)
    
    return sum(arr)
​