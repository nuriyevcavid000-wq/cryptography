import os
import hashlib

def prf(k, r, i):
    return hashlib.sha256(k + r + i.to_bytes(4,'big')).digest()

def enc(m, k):
    r = os.urandom(16)
    ks = b""
    i = 0
    while len(ks) < len(m):
        ks += prf(k, r, i)
        i += 1
    ks = ks[:len(m)]
    c = bytes([m[i] ^ ks[i] for i in range(len(m))])
    return r + c

def dec(c, k):
    r = c[:16]
    ct = c[16:]
    ks = b""
    i = 0
    while len(ks) < len(ct):
        ks += prf(k, r, i)
        i += 1
    ks = ks[:len(ct)]
    m = bytes([ct[i] ^ ks[i] for i in range(len(ct))])
    return m

k = os.urandom(16)
m = input().encode()

c = enc(m, k)
p = dec(c, k)

print(c)
print(p.decode())