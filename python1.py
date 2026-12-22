students = []
n = int(input("Enter number of students: "))

for i in range(n):
    name = input("Name: ")
    marks = float(input("Marks: "))
    students.append([marks, name])

students.sort(reverse=True)

print("\nRank  Name  Marks")
rank = 0
total = 0
for i in range(n):
    marks, name = students[i]
    if i == 0 or marks != students[i-1][0]:
        rank = i + 1
    total += marks
    print(rank, " ", name, " ", marks)

if n > 0:
    print("\nTopper:", students[0][1])
    print("Average:", round(total / n, 2))
