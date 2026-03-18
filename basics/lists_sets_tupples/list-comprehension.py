# list comprehension = A concise way to create lists in Python
#                      Compact and easier to read than traditional loops 
#       syntax       = [expression for value in iterable if condition]

#traditional method
doubles1= []
for x in range(1, 11):
    doubles1.append(x * 2)

print(doubles1)

# comprehension method
doubles2= [x * 2 for x in range(1, 11)]

print(doubles2)

# a few extra examples
triple= [x * 3 for x in range(1, 11)]
print(triple)

squared= [x * x for x in range(1, 11)]
print(squared)

fruits= ["apple", "orange", "banana", "coconut"]
UC_fruits= [fruit.upper() for fruit in fruits]
print(fruits)
print(UC_fruits)

# conditions
numbers= [1, -2, 3, -4, 5, -6]
positive_nums= [num for num in numbers if num >= 0]
print(positive_nums)
negative_num= [num for num in numbers if num< 0]
print(negative_num)
even_num= [num for num in numbers if num%2 == 0]
print(even_num)
odd_num= [num for num in numbers if num%2 == 1]
print(odd_num)

Grades= [85, 42, 79, 90, 56, 61, 30]
passing_grades= [grade for grade in Grades if grade >= 60]
print(passing_grades)