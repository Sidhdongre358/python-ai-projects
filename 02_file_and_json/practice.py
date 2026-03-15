import json

person = {
    "name": "Alice",
    "age": 30,
    "city": "New York",
    "skills": ["Python", "Data Analysis", "Machine Learning"]
}

# Save to JSON file
with open("person.json", "w") as f:
    json.dump(person, f, indent=2)

# Read back from file
with open("person.json", "r") as f:
    data = json.load(f)

# Formatted print
skills = ", ".join(data["skills"])
print(f"Name: {data['name']} | Skills: {skills}")