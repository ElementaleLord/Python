# 2d lists

fruits=     ["apple",  "orange",  "banana",  "coconut"]
vegetables= ["celery", "carrots", "potatoes","cabbage"]
meats=      ["chiken", "fish",    "turkey",  "beef"]

groceries= [fruits, vegetables, meats]

# displays like matrixes/arrays 
print(groceries[0][3])  #dislplay the element in index 3 of the list in index 0 aka "coconuts"
print(groceries[2])     #displays the list in index 2 aka meats=[]
print()

for collection in groceries:
    for food in collection:
        print(food, end="\t\t")
    print()
  
# numpad with 2D collections
num_pad= ((1,2,3),
          (4,5,6),
          (7,8,9),
          ("*",0,"#"))

for row in num_pad:
    for num in row:
        print(num, end=" ")
    print()