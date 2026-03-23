def power_mod(base, exp, mod):
    result = 1
    base = base % mod
    while exp > 0:
        if exp % 2 == 1:
            result = (result * base) % mod
        base = (base * base) % mod
        exp //= 2
    return result

p = int(input())
g = int(input())
a = int(input())
b = int(input())

A = power_mod(g, a, p)
B = power_mod(g, b, p)

s1 = power_mod(B, a, p)
s2 = power_mod(A, b, p)

print("Public key A:", A)
print("Public key B:", B)
print("Shared secret 1:", s1)
print("Shared secret 2:", s2)