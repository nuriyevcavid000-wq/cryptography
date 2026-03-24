# Cryptography Algorithms – Python Project

## How to Run

Make sure Python 3 is installed.

Run any file using:

```
python filename.py
```

Each program takes input from the console and prints output directly.

---

## Algorithms

### 1. GCD (Greatest Common Divisor)

Computes the GCD of two integers using the Euclidean Algorithm.

**How it works:**
Repeatedly replaces (a, b) with (b, a mod b) until b becomes 0.
The remaining value is the GCD.

---

### 2. Caesar and Affine Ciphers

**Caesar Cipher:**
Shifts each letter by a fixed value:
E(x) = (x + k) mod 26

**Affine Cipher:**
Uses a linear transformation:
E(x) = (a*x + b) mod 26

Decryption requires modular inverse of a.

---

### 3. One-Time Pad (OTP)

Encrypts a message using a random key of the same length.

**How it works:**

* Key is randomly generated
* Encryption: XOR(message, key)
* Decryption: XOR(ciphertext, key)

---

### 4. OTP with PRG

Uses a pseudo-random generator instead of a truly random key.

**How it works:**

* Seed is expanded using SHA-256
* Generated keystream is XORed with the message

---

### 5. Frequency Analysis Attack

Attempts to break a Caesar cipher using frequency of letters.

**How it works:**

* Finds most frequent letter
* Assumes it corresponds to 'E'
* Calculates shift and decrypts

---

### 6. CPA-Secure Encryption

Implements a more secure OTP-like scheme.

**How it works:**

* Uses random nonce
* Uses SHA-256 as pseudo-random function
* Generates keystream
* XOR with message

---

### 7. Extended Euclidean Algorithm

Finds x and y such that:
ax + by = gcd(a, b)

Used for modular inverse.

---

### 8. RSA Encryption

**Steps:**

1. Choose primes p, q
2. Compute n = p*q
3. Compute φ(n)
4. Choose e
5. Compute d

**Encryption:**
c = m^e mod n

**Decryption:**
m = c^d mod n

---

### 9. Diffie-Hellman Key Exchange

**How it works:**

* Compute A = g^a mod p
* Compute B = g^b mod p
* Shared secret:
  s = B^a mod p = A^b mod p

---

### 10. Pseudo-Random Generator (PRG)

**How it works:**

* Combines seed with counter
* Applies SHA-256
* Extracts bits from hash output
