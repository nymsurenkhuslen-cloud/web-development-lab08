# Caesar Cipher хэрэгжүүлэлт

def caesar_encrypt(plaintext, key):
    outText = []
    for eachLetter in plaintext:
        if eachLetter.isupper():
            # Том үсэг байвал ASCII кодоор нь шилжүүлнэ
            newLetter = chr((ord(eachLetter) - 65 + key) % 26 + 65)
            outText.append(newLetter)
        elif eachLetter.islower():
            # Жижиг үсэг байвал
            newLetter = chr((ord(eachLetter) - 97 + key) % 26 + 97)
            outText.append(newLetter)
        else:
            # Зай болон бусад тэмдэгтийг хэвээр үлдээнэ
            outText.append(eachLetter)
    return "".join(outText)

def caesar_decrypt(ciphertext, key):
    return caesar_encrypt(ciphertext, -key)

# Туршилт хийх хэсэг
if __name__ == "__main__":
    message = "ATTACK AT DAWN"
    key = 3
    
    encrypted = caesar_encrypt(message, key)
    decrypted = caesar_decrypt(encrypted, key)
    
    print("--- Caesar Cipher Туршилт ---")
    print(f"Эх текст (Plaintext): {message}")
    print(f"Шифрлэсэн (Ciphertext): {encrypted}")
    print(f"Тайлсан (Decrypted):   {decrypted}")
    
    print("\n--- Brute-force (Бүх боломжит түлхүүрийг шалгах) ---")
    for k in range(1, 27):
        print(f"Key {k:2d}: {caesar_decrypt(encrypted, k)}")