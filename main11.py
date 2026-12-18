word = input("Введите текст: ").lower()

vowels = "aeiou"

result = {
    "vowels": 0,
    "consonants": 0
}

for letter in word:
    if letter.isalpha():
        if letter in vowels:
            result["vowels"] += 1
        else:
            result["consonants"] += 1

print(result)
