# Membership operators = used to tst whether a value or variable is found in a sequence
#                        (string, list, tuple, set or dictionary)
#                        1. in 
#                        2. not in
# returns TRUE if the value is in the list return FALSE otherwise 
# not inverses this behavior
word= "APPLE"
students= {"Spongebob", "Patrick", "Sandy"}
grades= {"Sandy": "A", "Squidward": "B", "Spongebob": "C", "Patrick": "D"}
email= "Patrickfarah@123fakestreet.com"

# example on string
letter= input("Guess a letter in the secret word: ")
if letter in word:
    print(f"There is a {letter}")
else:
    print(f"{letter} was not found")

# example on sets 
student= input("Enter the name of a student: ")
if student not in students:
    print(f"{student} was not found")
else:
    print(f"There is a {student}")
        
#example on dictionaries
student= input("Enter the name of a student: ")
if student in grades:
    print(f"{student}'s grade is {grades[student]}")
else:
    print(f"{student} was not found")

if "@" in email and "." in email:
    print("valid email!")
else:
    print("Invalid email!")