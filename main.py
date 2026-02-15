import csv

name = input("Enter Student Name: ")
reg_no = input("Enter Register Number: ")

subjects = {}
n = int(input("Enter number of subjects: "))

for i in range(n):
    sub = input(f"Enter subject {i+1} name: ")
    mark = int(input(f"Enter {sub} mark: "))
    subjects[sub] = mark

total = sum(subjects.values())
average = total / n

if average >= 90:
    grade = "A"
elif average >= 75:
    grade = "B"
elif average >= 60:
    grade = "C"
else:
    grade = "Needs Improvement"

strong = max(subjects, key=subjects.get)
weak = min(subjects, key=subjects.get)

print("\n--- SMART RESULT ANALYSIS ---")
print("Total:", total)
print("Average:", average)
print("Grade:", grade)
print("Strength Subject:", strong)
print("Needs Improvement:", weak)

with open("results.csv", "a", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([name, reg_no, total, average, grade, strong, weak])
