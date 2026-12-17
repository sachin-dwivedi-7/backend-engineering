class BankAccount:
    def __init__(self,__balance):
        self.__balance = __balance

    def get_balance (self):
        return self.__balance 

    def deposit(self,amount):
        if amount>0:
          self.__balance +=amount
          return "Deposit successful"

        else:
            return "Invalid amount"


    def withdraw(self,amount) :   
        if amount <= 0:
            return "Invalid amount"
        elif amount>self.__balance:
            return "Insufficient Balance"
        else :
            self.__balance -= amount
            return "Withdrawal successful"
   
a1 = BankAccount(5000)

print(a1.withdraw(2000))
print(a1.get_balance())

print(a1.withdraw(4000))
print(a1.get_balance())

print(a1.withdraw(-500))
print(a1.get_balance())

