word1, word2 = input("Введите два слова: ").lower().split()

result1 = {}
result2 = {}

for letter in word1:
    if letter in result1:
        result1[letter] += 1
    else:
        result1[letter] = 1

for letter in word2:
    if letter in result2:
        result2[letter] += 1
    else:
        result2[letter] = 1

if result1 == result2:
    print("Anagram")
else:
    print("Not Anagram")
