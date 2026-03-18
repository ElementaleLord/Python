import math

#circles
radius = float(input("Enter the radius of a circle: "))

#circumference of circle
circumference = 2 * math.pi * radius
#are of a circle
area = math.pi * pow(radius, 2)

print(f"The circumference of the circle is: {round(circumference, 2)}cm")
print(f"The area of the circle is: {round(area, 2)}cm^2")
#right angled rectangle
a = float(input("Enter side A: "))
b = float(input("Enter side B: "))

#hypotenus of a right angled rectangle
c = math.sqrt(pow(a, 2) + pow(b, 2))

print(f"Side C = {c}")