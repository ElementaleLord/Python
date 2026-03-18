# dictionary = a collection of {key:value} pairs
#              ordered and changeable. NO duplicates

capitals= {"USA": "Washington D.C.",
           "India": "New Dehli",
           "China": "Beijing",
           "Russia": "Moscow"}

#print(dir(capitals))
#print(help(capitals))

# x={}.get("y") checks if the is a value "c" linked to the
#               key "y" and returns said value "c"from SET x={}
print(capitals.get("Japan")) # displays "none" as there is no Japan in the SET
print(capitals.get("USA"))   # displays "Washington D.C." as it is the linked value to the key

if (capitals.get("Japan")):
    print("That capitak exists")
else:
    print("That capital doesn't exist")
    
# .update({"x", "y"}) used to add a key and its value or modify the values of existing keys
capitals.update({"Germany": "Berlin"})
capitals.update({"USA": "Detroit"})
print(capitals)
capitals.update({"USA": "Washington D.C."})

# .pop("x") removes the specified key value pair
capitals.pop("China")
print(capitals)

# .popitem() removes the latest key value pair that was inserted
capitals.popitem()
print(capitals)

# .clear() clears the hole dictionary (self explanatory)

# .keys() grabs all the keys in a dictionary and only the keys
# returns an object resembeling a list
keys= capitals.keys()
print(keys)

# .values() grabs all the values in a dictionary and only the values
# returns an object resembeling a list
values= capitals.values()
print(values)

# .items() grabs the whole dictionary
# returns a dictionary object resembeling a 2D list of tuples
items= capitals.items()
print(items)
for key, value in capitals.items():
    print(f"{key}: {value}")