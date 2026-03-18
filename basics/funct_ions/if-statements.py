# if = Do some code IF some condition is True
#      Else do something else

#integer
age = int(input("Enter your age: "))
if age >= 100:
    print ("You are too old to sign up")
elif age < 0:
    print ("You haven't been born yet liar!")
elif age >= 18:
    print ("You are now signed up!")
else:
    print ("You must be 18+ to sign up")

#yes/no
response = input("Would you like some food? (Y/N): ")
if response == "Y":
    print ("Have some food!")
else:
    print ("No food for you!")

#strings
name = input("Enter your name: ")
if name == "":
    print("You did not type your name!")
else:
    print(f"Hello {name}")

#boolean
for_sale = True
if for_sale:
    print ("this item is for sale")
else:
    print ("This item is NOT for sale")
    
online = False
if online:
    print ("user is online")
else:
    print ("user is offline")