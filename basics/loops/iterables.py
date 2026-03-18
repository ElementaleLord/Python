# iterables = is a category and any object/collection that can return its elements one 
#             at a time, allowing it to be iterated over in a loop is an iterable

numbers = [1, 2, 3, 4, 5]
fruits= ("banana", "apple", "orange", "tomato", "cucumber")
parts= {"car", "mech", "wheel", "body", "mechanical"}
name= "Bro Code"
my_dictionary= {"A": 1,"B": 2,"C": 3,"D": 4,"E": 5}

# lists, sets, tupples, strings and dictionaries are all iterables
# number is a temp value and numbers is the iterable collection
for number in numbers:
    print(number, end="-")    
print()
for number in reversed(numbers):
    print(number, end="-")  
print()
for fruit in fruits:
    print(fruit, end="-")    
print()
for fruit in reversed(fruits):
    print(fruit, end="-")    
print()
for letter in name:
    print(letter, end="-")    
print()
for letter in reversed(name):
    print(letter, end="-")    
print()
for part in parts:
    print(part, end="-")
print()
# can not reverse a set you get error
for key, value in my_dictionary.items():
    print(f"{key}: {value}")

