import hashlib

def prg(seed, n):
    res = []
    for i in range(n):
        data = (str(seed) + str(i)).encode()
        h = hashlib.sha256(data).hexdigest()
        res.append(int(h, 16) % 26)
    return res

def enc(t, ks):
    r = ""
    for i in range(len(t)):
        if t[i].isalpha():
            r += chr((ord(t[i]) - 65 + ks[i]) % 26 + 65)
        else:
            r += t[i]
    return r

def dec(c, ks):
    r = ""
    for i in range(len(c)):
        if c[i].isalpha():
            r += chr((ord(c[i]) - 65 - ks[i]) % 26 + 65)
        else:
            r += c[i]
    return r

t = input().upper()
seed = input()

ks = prg(seed, len(t))

c = enc(t, ks)
p = dec(c, ks)

print(c)
print(p)