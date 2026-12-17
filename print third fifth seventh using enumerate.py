items = ["Apple", "Banana", "Mango", "Orange", "Grapes", "Papaya", "Guava"]

for index, item in enumerate(items, start=1):
    if index in (3, 5, 7):
        print(item)
