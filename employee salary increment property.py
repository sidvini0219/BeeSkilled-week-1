class Employee:
    def __init__(self, salary, increment):
        self.salary = salary
        self.increment = increment  # Percentage

    @property
    def salaryAfterIncrement(self):
        return self.salary + self.salary * self.increment / 100

    @salaryAfterIncrement.setter
    def salaryAfterIncrement(self, new_salary):
        self.increment = (new_salary - self.salary) / self.salary * 100


employee = Employee(50000, 10)
print("Salary after increment:", employee.salaryAfterIncrement)

employee.salaryAfterIncrement = 60000
print("Updated increment:", employee.increment, "%")
print("Updated salary after increment:", employee.salaryAfterIncrement)
