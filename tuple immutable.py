my_tuple = (10, 20, 30, 40)

print("Original tuple:", my_tuple)

try:
    my_tuple[0] = 100
except TypeError:
    print("A tuple cannot be changed in Python.")
