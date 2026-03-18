# module = a file containing code you want to include in your program
#          use 'import' to include a module (built-in or your own)
#          useful to break up a large program into reusable separate files

# for a list of all the built-in modules use help("modules") print it of-course
#print(help("modules"))

# to list on the function in a module use the name of the module instead of "modules" in the help function
#print(help("math"))

# to add a module we use
import time

# you can add an alias to you module name useful for long names
import math as m
#print (math.pi) # when alias is applied you have to use it no using the old name 
print (m.pi)
# its better to simply prefix the module-name (or an alias) before the method taken from it

# another way to import is to use 
# from module-name import something-specific
from random import randint
print (randint)
# this could lead to naming conflicts tho

# to create a custom module:
#   1. create a python file and give it a unique name
#   2. add your functions or values in that uniquely named file
#   3. then add "import file-name" at the top of your python project/file (without "" of course)
# used to separate the program into separate files (useful sometimes) 