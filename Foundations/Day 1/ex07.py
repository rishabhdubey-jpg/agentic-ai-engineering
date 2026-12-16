# 7. Classes

# Write a BankAccount class with a starting balance, a deposit(amount) method, and a withdraw(amount) method. If someone withdraws more than the balance, raise ValueError("Insufficient funds"). Create an account, do a few operations, and print the final balance.

class BankAccount():
    def __init__(self, balance: float = 0):
        self.balance = balance

    def deposit(self, amount: float = 0):
        self.balance += amount

    def withdraw(self, amount: float = 0):
        if amount > self.balance:
            raise ValueError("Insufficient Funds")
        self.balance -= amount

acc = BankAccount(1000)
acc.deposit(500)
acc.withdraw(300)
print(acc.balance)              # 1200

try:
    acc.withdraw(5000)
except ValueError as e:
    print("Error:", e)