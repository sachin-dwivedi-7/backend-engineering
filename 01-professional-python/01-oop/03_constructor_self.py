class Employee:
    def __init__(self):
        self.name = "Sachin"
        self.salary = 30000
        self.department = "Engineering"


e1 = Employee()
e2 = Employee()

e1.salary = 50000

print(e1.salary)
print(e2.salary)