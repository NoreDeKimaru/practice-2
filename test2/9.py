# === Завдання 9 === Бібліотека — Книга — Читач

from abc import ABC, abstractmethod
from datetime import date


class LibraryItem(ABC):
    def __init__(self, title, year):
        self.title = title
        self.year = year
    
    @abstractmethod
    def description(self):
        pass


class Book(LibraryItem):
    def __init__(self, title, year, author, pages):
        super().__init__(title, year)
        self.author = author
        self.pages = pages
    
    def description(self):
        return f"Книга «{self.title}», {self.author}, {self.year}, {self.pages} стор."


class Magazine(LibraryItem):
    def __init__(self, title, year, number, theme):
        super().__init__(title, year)
        self.number = number
        self.theme = theme
    
    def description(self):
        return f"Журнал «{self.title}» №{self.number}, {self.theme}, {self.year}"


class Reader:
    def __init__(self, name, ticket_number):
        self.name = name
        self.ticket = ticket_number
        self.borrowed = []
    
    def take_item(self, item: LibraryItem):
        self.borrowed.append(item)
        print(f"{self.name} взяв(ла): {item.description()}")
    
    def return_item(self, item: LibraryItem):
        if item in self.borrowed:
            self.borrowed.remove(item)
            print(f"{self.name} повернув(ла): {item.description()}")
        else:
            print("Такий примірник у читача не знайдено")


# Демонстрація
book1 = Book("Чиста архітектура", 2018, "Роберт Мартін", 432)
mag1 = Magazine("Linux Format", 2025, 3, "DevOps & AI")

reader1 = Reader("Юзер", "A-04219")
reader1.take_item(book1)
reader1.take_item(mag1)
reader1.return_item(book1)

print("\nЩо на руках:")
for item in reader1.borrowed:
    print(" •", item.description())