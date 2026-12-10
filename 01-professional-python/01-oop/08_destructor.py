class Student:
    def __init__(self, name):
        self.name = name
        print("Object initialized")

    def __del__(self):
        print("Object destroyed")


s1 = Student("Sachin")
s2 = s1

del s1

print(s2.name)

del s2