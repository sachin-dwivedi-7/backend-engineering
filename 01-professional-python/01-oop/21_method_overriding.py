class Employee:
    def work(self):
        print("Employee is working")


class Developer(Employee):
    def work(self):
        print("Developer is writing code")


class Tester(Employee):
    def work(self):
        print("Tester is testing software")


employees = [Employee(), Developer(), Tester()]

for employee in employees:
    employee.work()