class BankAccount:
    def __init__(self, acc_num, balance=0):
        self.acc_num = acc_num
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited {amount}. New balance: {self.balance}")
        else:
            print("Invalid deposit amount.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount.")
        elif amount > self.balance:
            print("Insufficient funds.")
        else:
            self.balance -= amount
            print(f"Withdrawn {amount}. New balance: {self.balance}")

    def display_balance(self):
        print(f"Account {self.acc_num} balance: {self.balance}")


class SavingAccount(BankAccount):
    def __init__(self, acc_num, balance=0, min_balance=1000):
        super().__init__(acc_num, balance)
        self.min_balance = min_balance

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount.")
        elif self.balance - amount < self.min_balance:
            print(
                f"Withdrawal denied. Minimum balance of {self.min_balance} must be maintained."
            )
        else:
            self.balance -= amount
            print(f"Withdrawn {amount}. New balance: {self.balance}")


class CurrentAccount(BankAccount):
    def __init__(self, acc_num, balance=0, overdraft_limit=5000):
        super().__init__(acc_num, balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount.")
        elif self.balance - amount < -self.overdraft_limit:
            print(
                f"Withdrawal denied. Overdraft limit of {self.overdraft_limit} exceeded."
            )
        else:
            self.balance -= amount
            print(f"Withdrawn {amount}. New balance: {self.balance}")

# BankAccount objects
acc1 = BankAccount("BA-101", 2500)
acc2 = BankAccount("BA-102", 500)

# SavingAccount objects (default min_balance=1000)
sav1 = SavingAccount("SA-201", 5000)
sav2 = SavingAccount("SA-202", 1500, min_balance=1000)

# CurrentAccount objects (default overdraft_limit=5000)
cur1 = CurrentAccount("CA-301", 2000)
cur2 = CurrentAccount("CA-302", 1000, overdraft_limit=3000)

# Quick test
acc1.deposit(500)
acc2.withdraw(700)       # Insufficient funds
acc1.display_balance()

sav1.withdraw(4200)      # Denied (would drop below 1000)
sav2.withdraw(400)       # Allowed (1100 left)
sav1.display_balance()

cur1.withdraw(6000)      # Allowed (-4000, within 5000 overdraft)
cur2.withdraw(5000)      # Denied (exceeds 3000 overdraft)
cur1.display_balance()
