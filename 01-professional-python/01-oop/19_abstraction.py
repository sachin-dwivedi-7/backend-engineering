from abc import ABC, abstractmethod


class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


class UPI(Payment):

    def pay(self, amount):
        print(f"₹{amount} paid using UPI")


class CreditCard(Payment):

    def pay(self, amount):
        print(f"₹{amount} paid using Credit Card")


p1 = UPI()
p2 = CreditCard()

p1.pay(500)
p2.pay(1000)