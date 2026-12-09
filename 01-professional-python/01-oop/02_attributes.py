class Mobile:
    pass

m1 = Mobile()
m1.price = 50000
m1.brand = "Apple"
m1.colour = "Black"


print(m1.price)
print(m1.brand)
print(m1.colour)

m1.price = 40000

print(m1.price)


m2 = Mobile()

m2.price = 30000
m2.brand = "Apple"
m2.colour = "Black"

print(m2.price)
print(m2.brand)
print(m2.colour)

m1.price = 60000

print(m1.price)
print(m2.price)


m3 = m1
m3.price = 80000

print(m1.price)
print(m2.price)
print(m3.price)

print(m1 is m3)
print(m2 is m3)