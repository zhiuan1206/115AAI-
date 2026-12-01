class Account:
    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount
            return True
        else:
            return False

    def check_balance(self):
        return self.balance


account_number, balance = input().split()
balance = int(balance)
account = Account(account_number, balance)

N = int(input())

for i in range(N):
    command, amount = input().split()
    amount = int(amount)

    if command == "deposit":
        account.deposit(amount)
    elif command == "withdraw":
        if account.withdraw(amount):
            print("Success")
        else:
            print("Insufficient funds")

print(f"Final Balance: {account.check_balance()}")