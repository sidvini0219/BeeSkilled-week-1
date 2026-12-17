name = input("Enter student name: ")
marks = int(input("Enter marks: "))
phone = input("Enter phone number: ")

message = "The name of the student is {}, his marks are {} and phone number is {}.".format(
    name, marks, phone
)
print(message)
