text = input("Введите числа: ").split()

numbers = {
    "one": 1,
    "two": 2,
    "three": 3,
    "four": 4,
    "five": 5
}

total = 0

for word in text:
    if word in numbers:
        total += numbers[word]

print(total)
