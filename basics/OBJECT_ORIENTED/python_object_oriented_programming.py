# object = a "bundle" of related attributes (variables) and methods (functions)
#          Ex. phone, cup, book
#          You need a "class" to crate many objects
# class = (blueprint) used to design the structure and layout of an object

# Classes can take up a-lot of room for better organization lets place the class in another file!
# NOTE: pls check object_storage for classes if none are present here
from storage.car import Car
from storage.phone import Phone

# To create an abject variable use a unique-name 'equals' then the-name-of-the-object followed by ()
# Then fill () with the attribute list required by the constructor you set in the object
car1 = Car("jaguar", 1967, "blue", False)
# NOTE: the 'self' parameter is provided behind the scenes

print(car1)
# Trying to print the object itself give the memory address where the objects is stored

# ATTRIBUTES
# To print an attribute use the attribute-access-operator(.) between the object-name and attribute-name
print(car1.model)
print(car1.year)
print(car1.color)
print(car1.for_sale)
# Second example
car2= Car("tank", 2468, "green", True)
print(car2.model)
print(car2.year)
print(car2.color)
print(car2.for_sale)

# METHODS
phone1= Phone("Apple", "red", 2015, True, 0.9)
phone1.status_check()
phone1.turn_off()
phone1.status_check()
phone1.turn_on()
phone1.status_check()