# 1. Хамгийн их ерөнхийлөн хуваагч (GCD) олох функц
def computeGCD(x, y):
    while(y):
        x, y = y, x % y
    return x

print("--- GCD Output ---")
print("1) GCD(123123, 123123123) =", computeGCD(123123, 123123123))
print("2) GCD(978, 89798763754892653453379597352537489494736) =", computeGCD(978, 89798763754892653453379597352537489494736))
print("3) GCD(1221, 1234567891011121314151617181920212223242526272829) =", computeGCD(1221, 1234567891011121314151617181920212223242526272829))

# 2. Өргөтгөсөн Евклидийн алгоритм (Extended Euclidean Algorithm - EGCD)
def extendedGCD(a, b):
    if a == 0:
        return b, 0, 1
    gcd, x1, y1 = extendedGCD(b % a, a)
    x = y1 - (b // a) * x1
    y = x1
    return gcd, x, y

def modInverse(a, m):
    gcd, x, y = extendedGCD(a, m)
    if gcd != 1:
        return "Инверс байхгүй (Харилцан анхны биш)"
    else:
        return (x % m + m) % m

print("\n--- Modular Inverse Output ---")
print("550 mod 1769 inverse =", modInverse(550, 1769))
print("24140 mod 40902 inverse =", modInverse(24140, 40902))
print("1234 mod 4321 inverse =", modInverse(1234, 4321))