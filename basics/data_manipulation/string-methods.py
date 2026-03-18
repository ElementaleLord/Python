#anything in {} is a variable

name = input("Enter your full name: ")
phone_number = input("Enter your phone number: ")

# Len({base}) gives the length of a string
# returns integer
result1 = len(name)
print(result1)
# {base}.find("{char}") will return the first ocurence of a given char (the position)
# returns integer
result2 = name.find(" ")
print(result2)
# {base}.rfind("{char}") will return the last ocurence of a given char (the position)
# returns integer
result3 = name.find("a")
result4 = name.rfind("a")
print(result3)
print(result4)
# {base}.capitalize() capitalizes the first letter in the string
# returns string
name = name.capitalize()
print(name)
# {base}.upper() makes all letters uppercase
# returns string
name = name.upper()
print(name)
# {base}.lower() makes all letters lowercase
# returns string
name = name.lower()
print(name)
# {base}.isdigit checks if a string contains only numerical digits
# returns bolean (false if has char)
# note: that space " " isn't a digit
result5 = name.isdigit()
print(result5)
# {base}.isalpha() checks if a string contains only alphabetical character
# returns bolean (false if has digits)
# note: that space " " isn't a character
result6 = name.isalpha()
print(result6)
# {base}.count("{char}") counts the amount of char in a variable
# returns integer
result7 = phone_number.count("-")
print(result7)
# {base}.replace("{char}","{char}") replaces one char by another char in a variable
# returns string
# note: if you want to remove a char then replace it with ""
result8 = phone_number.replace("-", " ")
print(result8)
#to find all string methods available run this command down below
#print(help(str))