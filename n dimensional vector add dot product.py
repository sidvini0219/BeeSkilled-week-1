class Vector:
    def __init__(self, components):
        self.components = components

    def __add__(self, other):
        if len(self.components) != len(other.components):
            raise ValueError("Vectors must have the same dimension.")
        return Vector([a + b for a, b in zip(self.components, other.components)])

    def __mul__(self, other):
        if len(self.components) != len(other.components):
            raise ValueError("Vectors must have the same dimension.")
        return sum(a * b for a, b in zip(self.components, other.components))

    def __str__(self):
        return str(self.components)


v1 = Vector([1, 2, 3])
v2 = Vector([4, 5, 6])
print("Sum:", v1 + v2)
print("Dot product:", v1 * v2)
