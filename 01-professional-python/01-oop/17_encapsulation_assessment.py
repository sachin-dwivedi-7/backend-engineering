class InventoryProduct:
    def __init__(self,name,__price,__stock):
        self.name = name
        self.__price = __price
        self.__stock = __stock

    @property
    def price(self):
            return self.__price

    @price.setter

    def price(self,new_price):
            if  new_price>0:
                self.__price = new_price
            else :
                print("Invalid price")

    def get_stock(self):
            return self.__stock

    def restock(self,quantity):
         if quantity>0:
              self.__stock+=quantity
              return "Stock updated"                
         else:
              return "Invalid quantity"

    def sell(self,quantity) :
        if quantity<=0:
              return"Invalid quantity"
        elif quantity > self.__stock:
           return "Insufficient stock"

        else:
             self.__stock-=quantity
             return "Sale successful"

p1 = InventoryProduct("Laptop", 50000, 10)

print(p1.price)

p1.price = 45000
print(p1.price)

p1.price = -1000
print(p1.price)

print(p1.get_stock())

print(p1.restock(5))
print(p1.get_stock())

print(p1.sell(8))
print(p1.get_stock())

print(p1.sell(20))
print(p1.sell(-2))
print(p1.restock(0))
print(p1.get_stock())