class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity


p1 = Product("TV", 10000, 12)
p2 = Product("Mobile", 12000, 22)

print(p1.name)
print(p1.price)
print(p1.quantity)

print(p2.name)
print(p2.price)
print(p2.quantity)