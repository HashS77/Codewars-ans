def is_valid_walk(walk):
    if len(walk)==10:
        count_n=0
        count_s=0
        count_w=0
        count_e=0
        for i in walk:
            if i=="n":
                count_n+=1
            elif i=="s":
                count_s+=1
            elif i=="w":
                count_w+=1
            elif i=="e":
                count_e+=1
        return count_n==count_s and count_w==count_e
    else:
        return False
            