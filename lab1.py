# Take input for 5 students
students = []

for i in range(5):
    name = input("Enter student name: ")
    marks = float(input("Enter marks: "))
    
    percentage = marks
    if percentage >= 90:
        grade = 'A'
    elif percentage >= 75:
        grade = 'B'
    elif percentage >= 50:
        grade = 'C'
    else:
        grade = 'D'
    
    students.append((name, marks, grade))

# store in file
with open("results.txt", "w") as f:
    for s in students:
        f.write(f"{s[0]},{s[1]},{s[2]}\n")

# read file and display topper
with open("results.txt", "r") as f:
    data = []
    for line in f:
        name, marks, grade = line.strip().split(",")
        data.append((name, float(marks), grade))

# sort by marks
data.sort(key=lambda x: x[1], reverse=True)

print("Topper:", data[0])
print("Sorted Results:")
for d in data:
    print(d)