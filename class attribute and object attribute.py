class Sample:
    a = 10

obj = Sample()

print("Class attribute before:", Sample.a)
print("Object value before:", obj.a)

obj.a = 0

print("Class attribute after:", Sample.a)
print("Object value after:", obj.a)

# No. obj.a creates/sets an instance attribute.
# Sample.a remains unchanged.
