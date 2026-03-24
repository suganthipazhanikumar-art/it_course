class Student:

    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

    def display(self):
        print("\nStudent Details")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Marks:", self.marks)

name = input("Enter Name: ")
age = int(input("Enter Age: "))
marks = int(input("Enter Marks: "))

s1 = Student(name, age, marks)
s1.display()