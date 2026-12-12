import time
from Crypto.Cipher import AES

key = b"mysecretkey12345"
v = b"initialseed12345"


def xor_b(x, y):
  return bytes(a ^ b for a, b in zip(x, y))


cipher = AES.new(key, AES.MODE_ECB)

for step in range(3):
  dt = f"{time.time():.6f}_{step}".encode()
  dt = (dt * 2)[:16]

  t = cipher.encrypt(dt)
  r = cipher.encrypt(xor_b(v, t))
  v = cipher.encrypt(xor_b(r, t))

  print(f"Step {step + 1} -> R: {r.hex()}")