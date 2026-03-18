# key arguments = an argument preceeded by an identifier
#                 helps with readability
#                 order of arguments doesn't matter
# argument      = 1. positional, 2. default, 3. KEYWORD, 4.arbitrary

def hello(greatting, title, first, last):
    print(f"{greatting} {title}{first} {last}")

# to use keyword arguments you add the name of the parameter followed by =
# this insures that the value is sent to that parameter
# Note: that like default arguments you have to place keyword arguments
#       after positional arguments !!!BUT THE ORDER DOESNT MATTER!!! like below 
hello("Hello", last="Squarepants", title="Mr.", first="Spongebob")

# end= and sep= here are them-self a keyword argument used in the print() function
for x in range(1, 11):
    print(x, end=" ")

print("1","2","3","4","5", sep=" ")

def get_phone(country, area, first, last):
    return f"{country}-{area}-{first}-{last}"

phone_num= get_phone(country=961, area=123, first=456, last=7891)

print(phone_num)