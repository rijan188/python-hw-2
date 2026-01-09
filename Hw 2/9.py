students = {
    "Alice": [("Math", 85), ("English", 92)],
    "Bob": [("Math", 78), ("English", 88)]
}

# Average marks
for name in students:
    total = 0
    for sub, mark in students[name]:
        total += mark
    avg = total / len(students[name])
    print(name, "Average:", avg)

# Subject topper
top_mark = 0
topper = ""

for name in students:
    for sub, mark in students[name]:
        if mark > top_mark:
            top_mark = mark
            topper = name

print("Topper:", topper)

# Add new student
name = input("Enter student name: ")
sub = input("Enter subject: ")
mark = int(input("Enter marks: "))

students[name] = [(sub, mark)]
print("Student added")
