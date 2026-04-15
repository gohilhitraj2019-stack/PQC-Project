import numpy as np

# Step 1: Setup
n = 3
q = 17

# Step 2: Key Generation
A = np.random.randint(0, q, (n, n))
s = np.random.randint(0, q, (n, 1))
e = np.random.randint(-1, 2, (n, 1))

b = (A @ s + e) % q

print("Public Key (A, b):")
print(A)
print(b)

print("\nPrivate Key (s):")
print(s)

# Step 3: Encryption
m = int(input("Enter message (0 or 1): "))
r = np.random.randint(0, 2, (n, 1))

c1 = (A.T @ r) % q
c2 = (b.T @ r + m) % q

print("\nCiphertext:")
print(c1, c2)

# Step 4: Decryption
decrypted = (c2 - (c1.T @ s)) % q

print("\nDecrypted message:")
print(int(decrypted[0][0] % 2))