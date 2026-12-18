data = {
    "name": "Ali",
    "age": None,
    "city": "",
    "role": "dev"
}

print(data)

result = {}

for key, value in data.items():
    if value != None and value != "":
        result[key] = value

print(result)
