print("tuple part")
students={"rohit","vansh","abhay","nirbhay","rohit","vansh"}
print(students)
students.add("shaffad")
students.add("naman")
print(students)

print("dect part ")
student={
    "rohit":80,
    "Vansh": 78,
    "naman": 39,
    "shaff": 100
}

for name, marks in student.items():
    if marks<60:
        print(f"{name} failed")
    elif marks >=60:
        print(f"{name} passed")
    else:
        print("distinction")
