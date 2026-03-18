# default arguments = A default value for certain parameters
#                     default is used when that argument is ommited                 
#                     make your functions more flexible, reduce # of arguments
# argument          = 1. positional, 2. DEFAULT, 3. keyword, 4.arbitrary

# add a default value by =# in the function parameter
# additional its good to note that default arguments 
# have to be placed after non-default/positional arguments
# like below for discount and tax
def net_price(list_price, discount=0, tax=0.05):
    return list_price * (1 - discount) * (1 + tax)

# so as this function has default arguments 
# it only NEEDS the list_price parameter data
print(net_price(500))

# but if we want to pass new data then it takes
# priorityover the default argument we set
print(net_price(500,0.1))
print(net_price(500,0.1,0))