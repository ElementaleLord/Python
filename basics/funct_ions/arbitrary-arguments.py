# arbitrary argmuments = are varying amount of arguments we dont know how many argument 
#                        the user is going to pass in when they invoke the function
# *args     = allows you to pass multiple non-keyword arguments (pack in tupple)
# **kwargs  = allows you to pass multiple keyword arguments (pack in dictionary)
#             * unpacking operator
# arguments = 1. positional, 2. defauot, 3. keyword, 4.ARBITRARY

# args
# adding * in the parameter makes the passed data be packed into a tuple
# name of the parameter is name of the tupple. name can be changed
def add(*args):
    print(type(args))
    total= 0
    for arg in args:
        total += arg
    return total

print(add(1, 2, 3))

def display_name(*things):
    for thing in things:
        print(thing, end=" ")

display_name("Dr.","Squarepants","Spongebob","bill")
print()

# kwargs
# adding ** in the parameter makes the passed data be packed into a dictionary
# name of parameter is name of dictionary. name can changed
def print_address(**kwargs):
    print(type(kwargs))
    for value in kwargs.values():
        print(value)
    for key in kwargs.keys():
        print(key)
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_address(street="123 FakeStreet",
              apt="100",
              city="Detroit",
              state="MI",
              zip="54321")

# Note: you must place your args arbitrary argument before your kwargs arbitrary argument
# so with your parameters make sure your keyword argument follow your positional arguments
# like in this small exercise
def shipping_label(*args, **kwargs):
    for arg in args:
        print(arg, end=" ")
    print()
    
    if "apt" in kwargs:
        print(f"{kwargs.get('street')} {kwargs.get('apt')}")
    elif "pobox" in kwargs:        
        print(f"{kwargs.get('street')}")
        print(f"{kwargs.get('pobox')}")
    else:        
        print(f"{kwargs.get('street')}")
    print(f"{kwargs.get('city')} {kwargs.get('state')} {kwargs.get('zip')}")

shipping_label("Dr.", "Spongebob", "Squarepants", "III",
               street="123 FakeStreet",
               pobox="PO Box #100",
               city="Detroit",
               state="MI",
               zip="54321")