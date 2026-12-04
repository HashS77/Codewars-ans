def binary_array_to_number(arr):
    number = 0
    for neg_idx, val in enumerate(reversed(arr), start=0):
        number += val*2**neg_idx
    return number
    
        
        