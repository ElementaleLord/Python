# variable scope = where a variable is visible and accessible
# scope resolution = (LEGB) Local -> Enclosed -> Global -> Built-in
# check LOCAL variables then ENCLOSED variables then GLOBAL variables then BUILT-IN variables

def func1():
    # variables declared within a function have a LOCAL scope
    x= 1
    def func3():
        # variables declared within a function then called from 
        # inside another function within the original function 
        # have an ENCLOSED scope like x in func1
        print(x)
    func3()

def func2():
    # functions cant see inside other function
    b= 2
    print(b, y)

# variables declared outside of any function have a GLOBAL scope

y= 5
func1()
func2()

from math import e
# variables imported from another file have a BUILT-IN scope