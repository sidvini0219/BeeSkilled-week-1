class TwoDVector:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def show(self):
        print(f"({self.x}, {self.y})")


class ThreeDVector(TwoDVector):
    def __init__(self, x, y, z):
        super().__init__(x, y)
        self.z = z

    def show(self):
        print(f"({self.x}, {self.y}, {self.z})")


v2 = TwoDVector(2, 3)
v3 = ThreeDVector(2, 3, 4)
v2.show()
v3.show()
