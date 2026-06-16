import json

students = [
    {"name": "Ravi", "age": 20, "city": "Delhi", "course": "Python", "marks": 85},
    {"name": "Priya", "age": 19, "city": "Mumbai", "course": "Java", "marks": 92},
    {"name": "Amit", "age": 21, "city": "Bangalore", "course": "Web", "marks": 68},
    {"name": "Sneha", "age": 20, "city": "Pune", "course": "Python", "marks": 78}
]

with open("students.json", "w") as f:
    json.dump(students, f, indent=4)

with open("students.json", "r") as f:
    data = json.load(f)

print(json.dumps(data, indent=4))

for student in data:
    if student["marks"] > 70:
        print(f"{student['name']} - {student['marks']}")

print(f"Total: {len(data)}")
