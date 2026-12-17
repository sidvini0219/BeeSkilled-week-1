class Calculator:
    def __init__(self, number):
        self.number = number

    def square(self):
        return self.number ** 2

    def cube(self):
        return self.number ** 3

    def square_root(self):
        return self.number ** 0.5

    @staticmethod
    def greet():
        print("Hello!")

number = float(input("Enter a non-negative number: "))
calculator = Calculator(number)

print("Square:", calculator.square())
print("Cube:", calculator.cube())
print("Square root:", calculator.square_root())

Calculator.greet()
