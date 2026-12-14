class Calculator:
    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def subtract(a, b):
        return a-b

    @staticmethod
    def multiply(a, b):
        return a*b

    @staticmethod
    def divide(a, b):
        if b==0:
            return "Cannot divide by zero"

        else:
            return a/b

print(Calculator.add(20, 10))
print(Calculator.subtract(20, 10))        
print(Calculator.multiply(20, 10))
print(Calculator.divide(20, 10))
print(Calculator.divide(20, 0))
