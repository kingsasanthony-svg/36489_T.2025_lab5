class BankAccount:
    def __init__(self, number, owner, balance=0):
        self.number = number
        self.owner = owner
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    @property
    def formatted_balance(self):
        return f"TShs {self.__balance:,}"

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be greater than 0")
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be greater than 0")
        if self.__balance - amount < 10000:
            raise ValueError("Must keep TShs 10,000")
        self.__balance -= amount

    def transfer(self, amount, other):
        if not isinstance(other, BankAccount):
            raise TypeError("Can only transfer to a BankAccount")
        if other is self:
            raise ValueError("Cannot transfer to the same account")
        self.withdraw(amount)       # if this fails, nothing is deposited
        other.deposit(amount)

    def __str__(self):
        return f"{self.number} {self.owner}: {self.formatted_balance}"

    def __repr__(self):
        return f"BankAccount({self.number!r}, {self.owner!r}, {self.__balance})"

    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.number == other.number

    def __hash__(self):
        return hash(self.number)

    def __lt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.balance < other.balance


neema = BankAccount("KB001", "Neema", 300000)
juma = BankAccount("KB002", "Juma", 120000)
amina = BankAccount("KB003", "Amina", 75000)

neema.transfer(50000, juma)

attempts = [
    lambda: juma.transfer(200000, amina),
    lambda: amina.transfer(5000, amina),
    lambda: neema.transfer(1000, "KB002"),
]
for attempt in attempts:
    try:
        attempt()
    except (ValueError, TypeError) as e:
        print(f"Rejected: {e}")

accounts = [neema, juma, amina]
for acc in sorted(accounts):
    print(acc)
print(accounts)

print(neema == BankAccount("KB001", "N. Mushi"), neema == juma)
total = sum(a.balance for a in accounts)
print(f"Total held: TShs {total:,}")

# print(acc) calls __str__ (the friendly, readable text for users).
# print(accounts) prints a list, and a list shows its items using __repr__
# (the unambiguous developer form that looks like the code to rebuild them).
# The total never changes because a transfer only moves money: withdraw
# removes exactly the amount that deposit adds. If the withdraw fails, the
# error stops the deposit from running, so money is never created or lost.
