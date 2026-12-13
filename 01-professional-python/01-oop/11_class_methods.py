class Employee:
      company = "Google"
      employee_count = 0

      def __init__ (self,name,salary):
         self.name = name 
         self.salary = salary
         Employee.employee_count+=1

      @classmethod
      def change_company(cls,newcompany):
        cls.company = newcompany

      @classmethod
      def get_count(cls):   
         return cls.employee_count  

e1 = Employee("Sachin ",13333)
e2  =Employee("Rahul",10000)
e3 = Employee("Rohit",10000)

Employee.change_company("Microsoft")

print(e1.company)
print(e2.company)
print(e3.company)
print(Employee.get_count())
      