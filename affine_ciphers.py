def mod_inverse(a, m):
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None

def affine_encrypt(text, a, b):
    result = ""
    for c in text:
        if c.isalpha():
            base = ord('A') if c.isupper() else ord('a')
            result += chr(((a * (ord(c) - base) + b) % 26) + base)
        else:
            result += c
    return result

def affine_decrypt(text, a, b):
    result = ""
    a_inv = mod_inverse(a, 26)
    for c in text:
        if c.isalpha():
            base = ord('A') if c.isupper() else ord('a')
            result += chr((a_inv * ((ord(c) - base) - b) % 26) + base)
        else:
            result += c
    return result

text = input()
a = int(input())
b = int(input())

enc = affine_encrypt(text, a, b)
dec = affine_decrypt(enc, a, b)

print(enc)
print(dec)