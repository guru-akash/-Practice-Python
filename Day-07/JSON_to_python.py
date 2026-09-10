import json

json_data = '{"name":"Guru","age":24,"course":"python"}'

student = json.loads(json_data)

print(student)

print(student["name"])