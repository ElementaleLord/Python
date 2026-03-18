import math

print ("arithmemetic operators: ")
friends = 5
#addition
friends = friends + 1
friends += 1
print (friends)
#subtraction
friends = friends - 2
friends -= 2
print (friends)
#multiplication
friends = friends * 3
friends *= 3
print (friends)
#devision
friends = friends / 2
friends /= 2
print (friends)
#exponentiation
friends = friends ** 2
friends **= 2
print (friends)
#modulus
friends = friends % 3
friends %= 3
print (friends)
print ("built in functions: ")
x= 3.14
y= -4
z= 5
#round(x) round to closest whole int
result1 = round(x)
print(result1)
#abs(y) absolute value of int
result2 = abs(y)
print(result2)
#pow(x,y) power of base int to a value of int
result3 = pow(4,3)
print(result3)
#max(x,y,z) maximum of list
result4 = max(x,y,z)
print(result4)
#min(x,y,z) minimum of list
result5 = min(x,y,z)
print(result5)
#use the math module by adding "import math" at the top of your code
print ("Math module: ")
x= 9
y= 9.9
#pi constant is math.pi
print (math.pi)
#exponential constant is math.e
print (math.e)
#math.sqrt(x) is the square root of int
result6 = math.sqrt(x)
print (result6)
#math.ceil round a float up
result7 = math.ceil(y)
print (result7)
#math.floor round a float down
result8 = math.floor(y)
print (result8)