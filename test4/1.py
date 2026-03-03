# === Завдання 1 ===

import requests

# GET-запит
url = "https://httpbin.org/get"
response = requests.get(url)

print("GET-запит")
print("Статус-код:", response.status_code)
print("\nЗаголовки:")
for k, v in response.headers.items():
    print(f"{k}: {v}")

print("\nТіло відповіді (перші 400 символів):")
print(response.text[:400], "...\n")

# POST-запит з даними
payload = {"username": "testuser", "password": "secret123", "role": "admin"}
url_post = "https://httpbin.org/post"
response_post = requests.post(url_post, json=payload)

print("POST-запит")
print("Статус-код:", response_post.status_code)
print("Відповідь сервера (json):")
print(response_post.json())