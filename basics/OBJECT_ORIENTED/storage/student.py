class Student:
    # class variables
    class_year = 2024
    num_students= 0
    
    def __init__(self, name, age):
        # instance variables
        self.name = name
        self.age = age
        # instead of self. which refers to each instance
        # use the name of the class to modify class variables
        Student.num_students+= 1
