class InvalidAgeError(Exception):
    pass
class InvalidMarksError(Exception):
    pass
def register_student():
    name = input("Enter name:")
    try:
        age = int(input("Enter age: "))
        marks = int(input("Enter marks: "))
        if age < 15 or age > 30:
            raise InvalidAgeError("Age must be between 15 and 30")
        if marks < 0 or marks > 100:
            raise InvalidMarksError("Marks must be between 0 and 100")

    except ValueError:
        print("value error")
    else:
        print("Student registered")
    finally:
        print("Registration completed")


register_student()
