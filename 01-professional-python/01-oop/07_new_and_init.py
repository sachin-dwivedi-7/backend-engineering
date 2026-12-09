class Book:
    def __new__(cls,title,price):
        print("Creating object")
        return super().__new__(cls)
    def __init__(self,title,price):
        print("Initializing object")
        self.title = title
        self.price = price

b1 = Book("Atomic Habits",500)
b2 = Book("Deep Work",400)

print(b1.title)
print(b1.price)

print(b2.title)
print(b2.price)
      