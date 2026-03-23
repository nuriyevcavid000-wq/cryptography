from collections import Counter

def dec(t, s):
    r = ""
    for c in t:
        if c.isalpha():
            b = ord('A') if c.isupper() else ord('a')
            r += chr((ord(c) - b - s) % 26 + b)
        else:
            r += c
    return r

t = input().upper()
f = Counter([c for c in t if c.isalpha()])
m = f.most_common(1)[0][0]
s = (ord(m) - ord('E')) % 26

print(dec(t, s))