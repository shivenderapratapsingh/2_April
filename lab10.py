import csv

students = []

def add_student():
    name = input("Name: ")
    marks = float(input("Marks: "))
    students.append([name, marks])

def save_csv():
    with open("students.csv","w",newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Name","Marks"])
        writer.writerows(students)

def show_topper():
    top = max(students, key=lambda x:x[1])
    print("Topper:", top)

def average():
    avg = sum(s[1] for s in students)/len(students)
    print("Average:", avg)

while True:
    print("1.Add 2.Topper 3.Average 4.Save 5.Exit")
    ch = input()

    if ch=="1":
        add_student()
    elif ch=="2":
        show_topper()
    elif ch=="3":
        average()
    elif ch=="4":
        save_csv()
    else:
        break