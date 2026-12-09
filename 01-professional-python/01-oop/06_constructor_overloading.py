class Laptop :
    def __init__(self,brand="Unknown", price = 0, ram =8):
        self.brand = brand
        self.price = price
        self.ram = ram

l1 = Laptop()
l2 = Laptop("HP")
l3 = Laptop("Dell", 50000)
l4 = Laptop("Asus", 70000, 16)

print(l1.brand)
print(l1.price)
print(l1.ram)

print(l2.brand)
print(l2.price)
print(l2.ram)

print(l3.brand)
print(l3.price)
print(l3.ram)

print(l4.brand)
print(l4.price)
print(l4.ram)

