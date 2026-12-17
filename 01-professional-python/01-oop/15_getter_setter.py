class Product:
    def __init__(self,name,__price):
        self.name =name
        self.__price= __price

    def get_price(self):
        return self.__price

    def set_price(self,new_price):
        if new_price>0:
           self.__price = new_price
           return "Price updated"
        else:
           return  "Invalid price" 

p1 = Product("Laptop", 50000)

print(p1.get_price())
print(p1.set_price(45000))
print(p1.get_price())
print(p1.set_price(-1000))
print(p1.get_price())       

p1.__price = -5000
print(p1.get_price())
print(p1.__dict__)

p1._Product__price = -9000

print(p1.get_price())
print(p1.__dict__)