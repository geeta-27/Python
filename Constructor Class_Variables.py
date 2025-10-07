# Class variables : Shared among all the instances of a class
#                   Defined outside the constructor
#                   Allow you to share the data among all objects created from that class

class Student:
    class_year=2024
    number_of_students=0

    def __init__(self, name, age):
        self.name=name
        self.age=age
        Student.number_of_students+=1

student1=Student("Spongebob", 21)
student2=Student("Patrick", 20)
student3=Student("Giraffe", 50)
student4=Student("Lion",38)

print(f"My graduating clas of {Student.class_year} has {Student.number_of_students}")
print(student1.name)
print(student2.name)
print(student3.name)
print(student4.name)
