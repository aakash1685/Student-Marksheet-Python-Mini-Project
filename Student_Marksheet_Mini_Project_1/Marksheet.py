NumOfStudents = int(input("Enter total studnets: "))
studentData = []

for i in range(NumOfStudents):
    print(f"Enter the data of student {i+1}")
    name = input("Enter the name : ")
    roll_no = int(input("Enter the roll number : "))
    marks = int(input("Enter the marks : "))

    if marks >= 95:
        grade = "A"
    elif marks >= 75:
        grade = "B"
    elif marks >= 55:
        grade = "C"
    elif marks >= 33:
        grade = "F"
    else:
        grade = "F"

    student = {
        "name" : name,
        "roll_no" : roll_no,
        "marks" : marks,
        "grade" : grade
    }

    studentData.append(student)

#Data Printing
print("\n All students data: ")

for s in studentData:
    print(f"{s['name']} , Roll Number-{s['roll_no']} , Marks-{s['marks']} , Grade-{s['grade']}")

#Passed Students
print("\n Passed students")
for s in studentData:
    if s['marks'] >= 33:
        print(f"{s['name']}, {s['marks']}")