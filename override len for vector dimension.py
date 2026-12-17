class Vector:
    def __init__(self, components):
        self.components = components

    def __len__(self):
        return len(self.components)


vector = Vector([1, 2, 3, 4, 5])
print("Dimension of vector:", len(vector))
