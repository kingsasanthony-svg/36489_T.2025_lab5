class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance          # read-only: no setter

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be greater than 0")
        self.__balance += amount


acc = BankAccount("Neema", 300000)
print(acc.balance)
acc.deposit(50000)
print(acc.balance)

try:
    acc.balance = 0
except AttributeError as e:
    print(f"AttributeError: {e}")

try:
    acc.balance()
except TypeError as e:
    print(f"TypeError: {e}")

# Why the brackets cause an error: acc.balance is a property, so reading it
# already runs the method and gives back the value (350000, an int).
# Adding () then tries to call that int like a function: 350000(), which
# is impossible, hence "'int' object is not callable".
