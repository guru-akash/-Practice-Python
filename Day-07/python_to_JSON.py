import json

student = {
    'name' : 'guru',
    'age' : 22,
    'course' : 'python'
}

json_data = json.dumps(student)

print(json_data)