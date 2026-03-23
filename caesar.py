def caesar_encrypt(text, shift):
    result = ""
    for c in text:
        if c.isalpha():
            base = ord('A') if c.isupper() else ord('a')
            result += chr((ord(c) - base + shift) % 26 + base)
        else:
            result += c
    return result

def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)

text = input()
shift = int(input())

enc = caesar_encrypt(text, shift)
dec = caesar_decrypt(enc, shift)

print(enc)
print(dec)