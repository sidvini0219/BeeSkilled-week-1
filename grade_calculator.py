
def calculate_average(marks):
    return sum(marks) / len(marks)


def calculate_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"


subjects = ["Telugu", "English", "Maths", "Science", "Social Studies"]

marks = []

for subject in subjects:
    m = float(input("Enter " + subject + " marks: "))
    marks.append(m)

average = calculate_average(marks)
grade = calculate_grade(average)

print("\n----- STUDENT RESULT -----")

for i in range(len(subjects)):
    print(subjects[i] + ":", marks[i])

print("Total Marks:", sum(marks), "/ 500")
print("Average:", average)
print("Grade:", grade)
