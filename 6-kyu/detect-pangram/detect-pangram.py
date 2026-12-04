def is_pangram(st):
    st = st.lower()  # Reassign the lowercase string
    letters = ''
    for i in st:
        if i not in letters:
            letters += i
            
    alphabets = 'abcdefghijklmnopqrstuvwxyz'
    for a in letters:
        if a in alphabets:
            alphabets = alphabets.replace(a, '')  # Remove the letter
            
    return not alphabets
​