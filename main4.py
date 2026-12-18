word = input("Введите слово: ")

result = {}

for letter in word:
    if letter in result:
        result[letter] += 1
    else:
        result[letter] = 1

for letter in word:
    if result[letter] == 1:
        print(letter)
        break
