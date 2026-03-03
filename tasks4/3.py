# === Завдання 3 ===

# 1. Встановити бібліотеку (один раз)
# pip install python-dotenv

# 2. Створити файл .env у корені проєкту:
# DB_URL=postgresql://user:verysecretpassword@localhost:5432/mydb
# API_KEY=sk-abcdefghijklmnopqrstuvwxyz1234567890

# 3. Код:

from dotenv import load_dotenv
import os

load_dotenv()          # завантажує .env

db_url = os.getenv("DB_URL")
api_key = os.getenv("API_KEY")

print("Підключення до бази даних:", db_url)
print("API ключ:", api_key[:10] + "..." + api_key[-4:])

# Чому паролі не можна писати в коді?
"""
1. Код потрапляє в git → паролі стають публічними
2. Різні оточення (dev, test, prod) — різні паролі
3. Аудит безпеки та compliance (GDPR, PCI DSS тощо)
4. Зміна пароля → потрібно міняти код і перезбирати/деплоїти
"""