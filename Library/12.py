import json

student = {
    "name": "Mrugaja",
    "age": 21,
    "course": "MCA"
}

result = json.dumps(student, indent=4)
print(result)
