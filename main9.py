words = input("Введите слова: ").split()

result = {}

for word in words:
    letter = word[0]

    if letter in result:
        result[letter].append(word)
    else:
        result[letter] = [word]

print(result)
