def egcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x1, y1 = egcd(b, a % b)
    return g, y1, x1 - (a // b) * y1

def modinv(e, phi):
    g, x, _ = egcd(e, phi)
    if g != 1:
        return None
    return x % phi

def rsa_keygen(p, q):
    n = p * q
    phi = (p - 1) * (q - 1)
    e = 65537
    if egcd(e, phi)[0] != 1:
        e = 3
        while egcd(e, phi)[0] != 1:
            e += 2
    d = modinv(e, phi)
    return n, e, d

def encrypt(m, e, n):
    return pow(m, e, n)

def decrypt(c, d, n):
    return pow(c, d, n)

p = int(input())
q = int(input())
m = int(input())

n, e, d = rsa_keygen(p, q)

c = encrypt(m, e, n)
pt = decrypt(c, d, n)

print(n)
print(e)
print(d)
print(c)
print(pt)