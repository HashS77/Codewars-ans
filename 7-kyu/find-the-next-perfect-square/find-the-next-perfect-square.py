def find_next_square(sq):
    num=sq**0.5
    return (num+1)**2 if num%1==0 else -1
    
​