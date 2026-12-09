class Student:
    pass


s1 = Student()
s2 = Student()
s3 = Student()

print(type(s1))
print(s1 is s2)
print(s2 is s3)

s4 = s1

print(s1 is s4)

print(id(s1))
print(id(s2))
print(id(s3))
print(id(s4))