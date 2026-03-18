# class variables = Shared among all instances of a class
#                   Defined outside the constructor
#                   Allow you to share data among ALL objects created from that class

# instance variables are defined inside the constructor
# class variables are defined outside the constructor


# NOTE: pls check the storage file for classes if none are present here
from storage.student import Student

student1= Student("Spongebob", 30)
student2= Student("Patrick", 35)
student3= Student("Squidward", 55)
student4= Student("Sandy", 27)

print(student1.name)
print(student1.age)
print(student1.class_year) # accessing class variable by instance-name (NOTE: Bad practice)
print(student2.name)
print(student2.age)
print(Student.class_year) # accessing class variable by class-name (NOTE: Good practice)
# its good practice to access a class variable by the name of 
# the class instead of by the name of an instance

# to modify class attributes use the 'class-name.'
# instead of 'self.' which refers only to each instance

print(f"My graduating class of {Student.class_year} has {Student.num_students} students")
print(student1.name)
print(student2.name)
print(student3.name)
print(student4.name)