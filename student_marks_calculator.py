
print("STUDENT MARKS CALCULATOR")

marks = []

for i in range(1, 6):
    mark = float(input(f"Enter marks for subject {i}: "))

    if mark < 0 or mark > 100:
        print("Invalid marks! Enter marks between 0 and 100.")
        break

    marks.append(mark)

if len(marks) == 5:
    total = sum(marks)
    percentage = total / 5

    if percentage >= 90:
        grade = "A"
    elif percentage >= 80:
        grade = "B"
    elif percentage >= 70:
        grade = "C"
    elif percentage >= 60:
        grade = "D"
    else:
        grade = "Fail"

    print("\n----- STUDENT RESULT -----")
    print("Total Marks:", total, "/ 500")
    print("Percentage:", percentage, "%")
    print("Grade:", grade)
