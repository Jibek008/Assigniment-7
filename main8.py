words = input("Введите слова: ").split()

result = {}

for word in words:
    length = len(word)

    if length in result:
        result[length].append(word)
    else:
        result[length] = [word]

print(result)
