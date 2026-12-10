class Employee:
    company = "Google"
    def __init__(self,name ,salary):
        self.name = name
        self.salary = salary
        self.skills =[]

e1 = Employee("Sachin",50000)
e2 = Employee("Rahul",60000)

e1.skills.append("Python")
e2.skills.append("Java")
Employee.company = "Microsoft"

e1.company = "Amazon"

print(e1.name)
print(e1.salary)
print(e1.company)
print(e1.skills)


print(e2.name)
print(e2.salary)
print(e2.company)
print(e2.skills)



