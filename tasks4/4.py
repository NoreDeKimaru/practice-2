# === Завдання 4 ===

# pip install pycryptodome

from hashlib import sha256
from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.Random import get_random_bytes
from Crypto.PublicKey import RSA
from Crypto.Signature import pkcs1_15
from Crypto.Hash import SHA256
import base64

# 1. Хешування (одностороннє)
message = "Привіт, це секретне повідомлення"
hash_obj = sha256(message.encode())
print("SHA-256 хеш:", hash_obj.hexdigest())

# 2. Симетричне шифрування AES
key = get_random_bytes(16)           # 128 біт
iv = get_random_bytes(16)

cipher = AES.new(key, AES.MODE_CBC, iv)
ciphertext = cipher.encrypt(message.encode() + b"\x00"*(16-len(message)%16))

print("\nAES шифр (base64):", base64.b64encode(iv + ciphertext).decode())

# Розшифрування
decipher = AES.new(key, AES.MODE_CBC, iv)
decrypted = decipher.decrypt(ciphertext).rstrip(b"\x00").decode()
print("Розшифровано:", decrypted)

# 3. RSA + цифровий підпис
key = RSA.generate(2048)
private_key = key
public_key = key.publickey()

# Підпис
h = SHA256.new(message.encode())
signature = pkcs1_15.new(private_key).sign(h)
print("\nЦифровий підпис (base64):", base64.b64encode(signature).decode()[:60] + "...")

# Перевірка підпису
try:
    pkcs1_15.new(public_key).verify(h, signature)
    print("Підпис валідний")
except:
    print("Підпис НЕ валідний")

print("\nГоловне:")
print("Хешування    → незворотне, перевіряє цілісність")
print("Шифрування   → оборотне, захищає конфіденційність")
print("Цифровий підпис → гарантує авторство та цілісність")