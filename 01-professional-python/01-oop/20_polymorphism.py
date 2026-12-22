class UPI:
    def pay(self, amount):
        print(f"₹{amount} paid using UPI")


class CreditCard:
    def pay(self, amount):
        print(f"₹{amount} paid using Credit Card")


class Cash:
    def pay(self, amount):
        print(f"₹{amount} paid using Cash")


def process_payment(payment_method, amount):
    payment_method.pay(amount)


p1 = UPI()
p2 = CreditCard()
p3 = Cash()

process_payment(p1, 500)
process_payment(p2, 1000)
process_payment(p3, 2000)