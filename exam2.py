students = [
    "Ali:حاضر\n",
    "Sara:غایب\n",
    "Reza:حاضر\n",
    "Mina:غایب\n"
]

try:
    with open("attendance.txt", "w", encoding="utf-8") as file:
        file.writelines(students)

    with open("attendance.txt", "r", encoding="utf-8") as file:
        content = file.read()

    student_count = len(students)

    print("Attendance List:")
    print(content)
    print("Number of students:", student_count)

except Exception as e:
    print("An error occurred:", e)