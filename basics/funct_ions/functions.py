# function = A block of reusable code
#            place () after the function name to invoke it
# argument = 1. POSITIONAL, 2. default, 3. keyword, 4.arbitrary

# definite a function by using def and adding (): after the
# function name. !!!FUNCTION NAME ARE UNIQUE!!!
def happy_birthday(x, age):
    print(f"Happy birthday to {x}!")
    print(f"you are {age}!")
    print("Happy birthday to you!")
    print()

# to call a function you write the function name and add ()
# when invoking a function you can pass data this is called an argument
# but you need a matching set of parameters !!!THE ORDER DOES MATTER!!!
happy_birthday("Bro", 20)
happy_birthday(30, "Steve")
happy_birthday("Joe", 40)

def display_invoice(username, amount, due_date):
    print(f"Hello {username}")
    print(f"Your bill of ${amount:.2f} is due: {due_date}")
    
display_invoice("Joe Schmo", 100.01, "01/02")

# return = statement used to end a function
#          and send a result back to the caller
def add(x,y):
    z= x + y
    return z

def sub(x,y):
    z= x - y
    return z

def mul(x,y):
    z= x * y
    return z

def div(x,y):
    z= x / y
    return z

print(add(1,2))
print(sub(1,2))
print(mul(1,2))
print(div(1,2))

def create_name(first, last):
    first= first.capitalize()
    last= last.capitalize()
    return first + " " + last

full_name = create_name("spongebob", "squarepants")

print (full_name)