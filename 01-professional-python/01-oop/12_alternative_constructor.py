class Product:
        def __init__(self,name,price,quantity):
           self.name = name
           self.price = price
           self.quantity = quantity

        @classmethod
        def from_string(cls,data):
              name,price,quantity = data.split(",")
              return cls(name,int(price),int(quantity))

p1 = Product.from_string("Laptop,50000,5")
p2 = Product.from_string("Mobile,20000,10")


print(p1.name)
print(p1.price)
print(p1.quantity)


print(p2.name)
print(p2.price)
print(p2.quantity)

