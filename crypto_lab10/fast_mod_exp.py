def fast_mod_exp(base: int, exp: int, mod: int) -> int:
  result = 1
  base = base % mod
  step = 0
  while exp > 0:
    bit = exp & 1
    if bit == 1:
      result = (result * base) % mod
    print(
        f"Алхам {step}: bit={bit}, result={result}, base={base}, exp={exp}"
    )
    base = (base * base) % mod
    exp >>= 1
    step += 1
  return result


ans = fast_mod_exp(7, 560, 1000)
print("Хариу (7^560 mod 1000):", ans)