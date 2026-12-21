class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary

    def show_details(self):
      print (self.name)   
      print(self.salary)

class Developer(Employee):
   def __init__(self,name,salary,language):
      super().__init__(name,salary)  
      self.language = language


   def show_language(self):  
      print(self.language)

d1 = Developer("Sachin", 50000, "Python")

d1.show_details()
d1.show_language()      

