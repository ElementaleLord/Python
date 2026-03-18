
# syntax for a class
# 
# class class-name:
#   def __init__(self, attribute-name):
#       self.attribute-name = attribute-name



class Car:
    # a constructor for the object
    def __init__(self, model, year, color, for_sale):
        # to add attributes to the object 'blueprint' use:
        # self.attribute-name = attribute-name
        # make sure to add the attribute as a parameter in the constructor
        self.model = model
        self.year = year
        self.color = color
        self.for_sale = for_sale