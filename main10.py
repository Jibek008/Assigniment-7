n = int(input("Количество предметов: "))

grades = {}

for i in range(n):
    subject, score = input().split()

    grades[subject] = int(score)

print(grades)

max_subject = max(grades, key=grades.get)

print(max_subject)
