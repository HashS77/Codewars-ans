def sort_array(source_array):
    # 1. Extract all odd numbers and sort them in ascending order
    odds = iter(sorted(x for x in source_array if x % 2 != 0))
    
    # 2. Rebuild the list: pull the next sorted odd if x is odd, else keep x
    return [next(odds) if x % 2 != 0 else x for x in source_array]
​