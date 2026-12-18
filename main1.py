text = input("Введите предложение: ")

words = text.split()

result = {}

for word in words:
    if word in result:
        result[word] += 1
    else:
        result[word] = 1

print(result)
