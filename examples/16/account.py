class Account:
    bank = "Python Bank"                   # a class attribute: shared by every account

    def __init__(self, owner, balance=0):
        self.owner = owner                 # instance attributes: each account has its own
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        return self.balance

    def __str__(self):
        return f"{self.owner}: {self.balance}"

    def __repr__(self):
        return f"Account({self.owner!r}, {self.balance})"


a = Account("Sara")
b = Account("Ali", 50)
a.deposit(30)
print(a, b)
print(repr(a), a.bank, b.bank)
print(isinstance(a, Account), type(b).__name__)
