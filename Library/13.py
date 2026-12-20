import json

data = '{"name": "Rahul", "age": 22}'

student = json.loads(data)

print("Name:", student["name"])
print("Age:", student["age"])
