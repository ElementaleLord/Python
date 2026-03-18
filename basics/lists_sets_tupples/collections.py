# collection = single "variable" used t store multiple values
#    List  = [] ordered and changeable. duplicates OK
#    Set   = {} unordered and immutable, but Add/Remove ok. NO duplicates
#    Tuple = () ordered and unchangeable. duplicates OK. FASTER

print("LIST:")

fruits= ["apple", "orange", "banna", "coconut","pine"]

print(fruits)        #displays the whole list
print(fruits[2])     #displays only index 2
print(fruits[:2])    #displays only tindex 0 to 2
print(fruits[::2])   #displays only every second index
print(fruits[::-1])  #displays the whole list in reverse
for fruit in fruits: 
    print(fruit)     #displays the whole list indevidually
    
print("collection methods:")

# dir(x=[]) tells you the valid methods to use on the list
#print(dir(fruits))

# help(x=[]) tells you the description of the methods available
#print(help(fruits))

# len(x=[]) tells you length of the list
# outputs an integer
print(len(fruits))

# "y" in x=[] tells you if "y" is in x=[]
# ouputs a bollean
print("apple" in fruits)
print("pineapple" in fruits)

# changing lists
fruits[0]= "pineapple"
print(fruits)

# .append() adds an elemnt to the end of a list
# outputs string
fruits.append("apple")
print(fruits)

# .remove("x") removes the element specified
# outputs string
fruits.remove("apple")
print(fruits)

# .insert(0, "x") inserts an elements at the specified index
# outputs string
fruits.insert(0, "cucumber")
print(fruits)

# .sort() sorts a list alphebatically
# outputs string
fruits.sort()
print(fruits)

# .reverse() rerverses a list
# outputs string
fruits.reverse()
print(fruits)

# .clear clears/empties a list
# outputs string
fruits.clear()
print(fruits)

fruits= ["apple", "apple", "banna", "coconut","pine"]
print(f"new list: \n{fruits}")

# .index("x") returns the index of "x" in the list
# outputs integer
print(fruits.index("apple"))

# .count("x") counts the nummber of "x" in the list
#outputs integer
print(fruits.count("apple"))

print("SET:")
fruits= {"apple", "orange", "banna", "coconut","pine","apple"}
print(fruits)

# we can use the dir() function to see valid methods 
# and the help() function for there description

fruits.add("pineapple") #adds an element at the end of the list
print(fruits)

fruits.remove("apple") #removes the specified element
print(fruits)

fruits.pop()           #removes the first element 
print(fruits)          #(note: due to sets being unordered this is random)

print("TUPLE:")
fruits= ("apple", "apple", "banna", "coconut","pine")
print(fruits)

# we can use the dir() function to see valid methods 
# and the help() function for there description

print(fruits.count("apple"))
for fruit in fruits:
    print(fruit)