mark1 = float(input("Enter marks in subject 1: "))
mark2 = float(input("Enter marks in subject 2: "))
mark3 = float(input("Enter marks in subject 3: "))

total_percentage = (mark1 + mark2 + mark3) / 3

if mark1 >= 33 and mark2 >= 33 and mark3 >= 33 and total_percentage >= 40:
    print("Pass")
else:
    print("Fail")
