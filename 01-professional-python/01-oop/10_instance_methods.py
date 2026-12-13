class BankAccount:
    def __init__(self,name,balance):
        self.name = name
        self.balance = balance


    def deposit(self,amount):  
        self.balance+=amount


    def withdraw(self,amount):
        if amount <= self.balance:
            self.balance-=amount

        else:
            print("Insufficient Balance")   

    def get_balance(self):
        return self.balance    

a1 = BankAccount("Sachin",5000)

a1.deposit(3000)
a1.withdraw(2000)
a1.withdraw(10000)
a1.deposit(1000)

print(a1.get_balance())

    
