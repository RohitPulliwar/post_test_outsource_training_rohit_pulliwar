import os

with open("employees.txt", "w") as f:
    f.write("Employee1, 50000\n")
    f.write("Employee2, 60000\n")
    f.write("Employee3, 55000\n")
    f.write("Employee4, 70000\n")
    f.write("Employee5, 65000\n")

print("file:")
with open("employees.txt", "r") as f:
    print(f.read())
with open("employees.txt", "a") as f:
    f.write("Employee6, 72000\n")
    f.write("Employee7, 68000\n")
print("Updated file:")
with open("employees.txt", "r") as f:
    print(f.read())
if os.path.exists("employees.txt"):
    print("File exists!")
os.remove("employees.txt")
print("File deleted!")