word = input("Введите слово: ")

result = {}

for letter in word:
    if letter in result:
        result[letter] += 1
    else:
        result[letter] = 1

max_letter = max(result, key=result.get)

print(max_letter)
