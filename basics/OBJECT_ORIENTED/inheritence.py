# Inheritance = Allows a class to inherit attributes and methods from another class
#               Helps with code reusability and extensibility
#  syntax     = class Child(Parent):

# child classes are known as sub classes
# parent classes are known as super classes

# NOTE: pls check the storage file for classes if none are present here
from storage.dog import Dog
from storage.cat import Cat
from storage.mouse import Mouse

dog= Dog("Rex", "german_shepard", "white-black-brown", True, "Darkness Ice" )
cat= Cat("Garfield", "tabby", "orange", False, "Fire Support")
mouse= Mouse("Jerry", "rat", "brown-tan")

print(f"\n{dog.name} {dog.breed} {dog.color}")
print(f"living: {dog.is_alive}")
print(f"magic: {dog.magical_alinement}")
dog.eat()
dog.bark()
dog.sleep()


print(f"\n{cat.name} {cat.breed} {cat.color}")
print(f"living: {cat.is_alive}")
print(f"magic: {cat.magical_alinement}")
cat.eat()
cat.meow()
cat.sleep()


print(f"\n{mouse.name} {mouse.breed} {mouse.color}")
print(f"living: {mouse.is_alive}")
print(f"magic: {mouse.magical_alinement}")
mouse.eat()
mouse.squeak()
mouse.sleep()