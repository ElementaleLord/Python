# Match-case statement (switch): An alternative o using 'elif' statements
#                                Execute some code if a value matches a 'case'
#                                Benefits: cleaner and syntax is more readable
# match expresion:
#    case int/char/string/var:
#        code block
#    case var:
#        code block
#    case _:
#        this code block is tried as the default case thanks to the wildcard

def day_of_week(day):
    match day:# our expresion
        case 1:# checks if our expression is equal to case
            return "It is Sunday"
        case 2:
            return "It is Monday"
        case 3:
            return "It is Tuesday"
        case 4:
            return "It is Wednesday"
        case 5:
            return "It is Thursday"
        case 6:
            return "It is Friday"
        case 7:
            return "It is saturday"
        case _: # this a wild card case it replaces the else in an if-else chain
            return "Invalid day!"

print(day_of_week(1))