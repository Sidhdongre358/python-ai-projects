import json

# ✅ Dictionary → JSON string  (like Jackson ObjectMapper in Java)
person = {"name": "Rahul", "age": 25, "city": "Pune"}
json_string = json.dumps(person, indent=2)
print(json_string)
# {
#   "name": "Rahul",
#   "age": 25,
#   "city": "Pune"
# }

# ✅ JSON string → Dictionary
json_data = '{"name": "Rahul", "age": 25}'
person = json.loads(json_data)
print(person["name"])    # Rahul

# ✅ Save dictionary to JSON file
with open("person.json", "w") as f:
    json.dump(person, f, indent=2)

# ✅ Read JSON file into dictionary
with open("person.json", "r") as f:
    data = json.load(f)
    print(data["name"])   # Rahul



