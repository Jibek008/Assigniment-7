students = {}

for i in range(4):
    name, score = input('Имя студентов: ').split()

    students[name] = int(score)

print(students)

for name, score in students.items():
    if score >= 60:
        print(f"{name}: Pass")
    else:
        print(f"{name}: Fail")
