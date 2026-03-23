import random
import string

def generate_key(length):
    return ''.join(random.choice(string.ascii_uppercase) for _ in range(length))

def otp_encrypt(text, key):
    result = ""
    for i in range(len(text)):
        if text[i].isalpha():
            base = ord('A')
            t = ord(text[i].upper()) - base
            k = ord(key[i]) - base
            result += chr((t + k) % 26 + base)
        else:
            result += text[i]
    return result

def otp_decrypt(cipher, key):
    result = ""
    for i in range(len(cipher)):
        if cipher[i].isalpha():
            base = ord('A')
            c = ord(cipher[i]) - base
            k = ord(key[i]) - base
            result += chr((c - k) % 26 + base)
        else:
            result += cipher[i]
    return result

text = input().upper()
key = generate_key(len(text))

enc = otp_encrypt(text, key)
dec = otp_decrypt(enc, key)

print(key)
print(enc)
print(dec)