class Programmer:
    company = "Microsoft"

    def __init__(self, name, language, role):
        self.name = name
        self.language = language
        self.role = role

    def display(self):
        print("Name:", self.name)
        print("Company:", self.company)
        print("Programming language:", self.language)
        print("Role:", self.role)

programmer1 = Programmer("Asha", "Python", "Software Developer")
programmer2 = Programmer("Ravi", "Java", "Software Engineer")

programmer1.display()
print()
programmer2.display()
