class BankAccount:
    def __init__(self, name, balance=0, account_type="Savings"):
        self.name = name
        self.balance = balance
        self.account_type = account_type


a1 = BankAccount("Sachin")
a2 = BankAccount("Rahul", 5000)
a3 = BankAccount("Aman", 10000, "Current")

print(a1.name)
print(a1.balance)
print(a1.account_type)

print(a2.name)
print(a2.balance)
print(a2.account_type)

print(a3.name)
print(a3.balance)
print(a3.account_type)