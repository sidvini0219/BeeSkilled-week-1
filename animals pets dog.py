class Animals:
    pass


class Pets(Animals):
    pass


class Dog(Pets):
    def bark(self):
        print("Bow bow!")


dog = Dog()
dog.bark()
