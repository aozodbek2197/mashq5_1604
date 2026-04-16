# 1-mashq
from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

class Click(Payment):
    def pay(self, amount):
        print(f"Click orqali {amount} tolandi")

class Payme(Payment):
    def pay(self, amount):
        print(f"Payme orqali {amount} tolandi")

p = Click()
p.pay(100)
# 2-mashq
class User:
    def login(self):
        print("Oddiy user login")

class Admin(User):
    def login(self):
        print("Admin login")

users = [User(), Admin()]
for u in users:
    u.login()
# 3-mashq
class FileManager:
    def write(self, text):
        with open("test.txt", "w") as f:
            f.write(text)

    def read(self):
        with open("test.txt", "r") as f:
            return f.read()
# 4-mashq
class Singleton:
    _instance = None

    def __new__(cls):
        if not cls._instance:
            cls._instance = super().__new__(cls)
        return cls._instance

a = Singleton()
b = Singleton()
print(a == b)
# 5-mashq
class Counter:
    def __init__(self, max):
        self.max = max

    def __iter__(self):
        self.n = 0
        return self

    def __next__(self):
        if self.n < self.max:
            self.n += 1
            return self.n
        raise StopIteration

for i in Counter(3):
    print(i)
