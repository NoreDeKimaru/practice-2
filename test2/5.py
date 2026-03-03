# === Завдання 5 ===

class BankAccount:
    def __init__(self, owner, initial=0):
        self.owner = owner
        self.__balance = max(0, initial)   # не дозволяємо від'ємний старт
    
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"+{amount} грн. Баланс: {self.__balance} грн")
        else:
            print("Сума поповнення має бути > 0")
    
    def withdraw(self, amount):
        if amount <= 0:
            print("Сума зняття має бути > 0")
        elif amount > self.__balance:
            print("Недостатньо коштів")
        else:
            self.__balance -= amount
            print(f"-{amount} грн. Залишок: {self.__balance} грн")
    
    def get_balance(self):
        return self.__balance


acc = BankAccount("Юзер", 3500)
acc.deposit(1200)
acc.withdraw(5000)      # помилка
acc.withdraw(4000)
print("Поточний баланс:", acc.get_balance())

# acc.__balance = -1000000   # НЕ спрацює напряму
print("Спроба acc.__balance =", acc._BankAccount__balance)  # доступ через name mangling (не рекомендується)