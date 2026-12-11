
names = []
marks = []

print("STUDENT MARKS ANALYSIS")

for i in range(10):
    name = input(f"Enter name of student {i+1}: ")
    mark = float(input(f"Enter marks of {name}: "))

    names.append(name)
    marks.append(mark)

# Calculate class average
average = sum(marks) / len(marks)

# Find highest and lowest marks
highest = max(marks)
lowest = min(marks)

print("\n----- CLASS RESULT -----")

# Display topper
print("Topper(s):")
for i in range(10):
    if marks[i] == highest:
        print(names[i], "-", marks[i])

# Display lowest scorer
print("\nLowest Scorer(s):")
for i in range(10):
    if marks[i] == lowest:
        print(names[i], "-", marks[i])

# Display class average
print("\nClass Average:", round(average, 2))

# Count students above average
above_average = 0

for mark in marks:
    if mark > average:
        above_average += 1

print("Students scoring above average:", above_average)
