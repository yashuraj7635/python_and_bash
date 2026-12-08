

student={ "yash": 90, "harsh": 85, "uttam": 92}

action =input("what do you want to do (add, update, print): ")

if action == "add":
    student_name=input("Enter the student's name: ")
    grades=int(input("Enter the student's grade: "))
    student[student_name] = grades
    print(f"Added {student_name} with grade {grades} \n now dictionary is {student}.")
elif action == "update":
    student_name=input("Enter the student's name: ")
    grades=int(input("Enter the new grade: "))
    if student_name in student:
        student[student_name] = grades
        print(f"Updated {student_name}'s grade to {grades} \n now dictionary is {student}.")
    else:
        print("Student not found.")
elif action == "print":
    print(student)
else:
    print("Invalid action.")
    