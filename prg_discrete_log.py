import hashlib

def prg(seed, n):
    out = []
    counter = 0
    while len(out) < n:
        data = (seed + str(counter)).encode()
        hash_val = hashlib.sha256(data).hexdigest()
        bits = bin(int(hash_val, 16))[2:]
        for b in bits:
            if len(out) < n:
                out.append(int(b))
            else:
                break
        counter += 1
    return out

seed = input()
n = int(input())

bits = prg(seed, n)

print(bits)