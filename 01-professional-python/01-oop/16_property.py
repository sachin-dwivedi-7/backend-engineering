class Product:
    def __init__(self,name,__price):
        self.name =name
        self.__price = __price

    @property

    def price(self) :
        return self.__price

    @price.setter

    def price(self,new_price):
        if new_price>0:
          self.__price = new_price

        else:
            print("Invalid price") 
         
    
p1 = Product("Laptop", 50000)

print(p1.price)

p1.price = 45000
print(p1.price)

p1.price = -1000
print(p1.price)

   