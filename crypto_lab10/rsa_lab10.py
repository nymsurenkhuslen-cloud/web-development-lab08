import math


def mod_inverse(e: int, phi: int) -> int:
  old_r, r = e, phi
  old_s, s = 1, 0
  while r != 0:
    q = old_r // r
    old_r, r = r, old_r - q * r
    old_s, s = s, old_s - q * s
  if old_r != 1:
    raise ValueError("Урвуу элемент олдохгүй байна.")
  return old_s % phi


p, q = 61, 53
n = p * q
phi = (p - 1) * (q - 1)
e = 17
assert math.gcd(e, phi) == 1
d = mod_inverse(e, phi)

msg = 65
cipher = pow(msg, e, n)
decrypted = pow(cipher, d, n)

print(f"n={n}, phi={phi}, e={e}, d={d}")
print(f"Plaintext : {msg}")
print(f"Ciphertext: {cipher}")
print(f"Decrypted : {decrypted}")