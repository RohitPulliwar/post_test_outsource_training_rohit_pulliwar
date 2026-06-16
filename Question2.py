class person:
    def walk(self,name):
        print(f"{name} is walkin")
    def talk(self,name):
        print(f"{name} is talkin")

class student(person):
    def study(self,name):
        print(f"{name} is stydin")

class teacher(person):
    def teach(self,name):
        print(f"{name} is teaching")
print("teacher class   ")
t=teacher()
t.talk("rahul")
t.teach("rahul")
t.walk("rahul")
print("student class")
s=student()
s.study("rohit")
s.talk("rohit")
s.walk("rohit")