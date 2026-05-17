# Program to solve an expression using OOP concepts

class Calculator:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def add(self):
        return self.a + self.b

    def subtract(self):
        return self.a - self.b

    def multiply(self):
        return self.a * self.b

    def divide(self):
        if self.b != 0:
            return self.a / self.b
        else:
            return "Cannot divide by zero"


# Taking input from user
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

# Create object
calc = Calculator(num1, num2)

# Perform operations
print("Addition:", calc.add())
print("Subtraction:", calc.subtract())
print("Multiplication:", calc.multiply())
print("Division:", calc.divide())