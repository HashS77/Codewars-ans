def fake_bin(x):
    fake = ''
    for i in x:
        i = int(i)
        if i<5:
            i=0
        else:
            i=1
        i=str(i)
        fake = fake+i
    return fake