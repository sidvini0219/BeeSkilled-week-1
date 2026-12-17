class Vector:
    def __init__(self, x, y, z):
        self.x, self.y, self.z = x, y, z

    def __str__(self):
        return f"{self.x}i + {self.y}j + {self.z}k"


vector = Vector(7, 8, 10)
print(vector)
