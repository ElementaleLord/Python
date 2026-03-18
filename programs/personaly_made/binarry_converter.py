import math
power_level= 0
bi= 0
fbi= 0.0
power_level2= -1
neg= False
run= True
while run:
    # getting the decimal to convert
    num= float( input("Enter a decimal to convert : "))
    # saving original decimal for later display
    num2= num
    # checking if decimal is negative or not
    if (num<0):
        num*= -1
        neg= True
    else:
        neg= False
    # saving the value after float point
    point= num % 1
    # start calculating binary using power method
    while (num!=0):
        bi+= int( int( pow( 10, power_level)) * int( num % 2))
        num= int( num / 2)
        power_level+= 1
    # start calculation the part after float point using power method up to -10
    while True:
        if (power_level2 < -10):
            break
        fbi += float( float( pow( 10, power_level2)) * int( (point * 2) // 1))
        point= float( (point * 2) % 1)
        power_level2-= 1
    # combining the binary and float_binary to get the total
    final= bi+fbi
    # display the result based on if negative or not
    if (neg):
        print(f"the binary equivalent to {num2} is : -0{final}")  
    else:
        print(f"the binary equivalent to {num2} is : 0{final}")
    # reset all base values
    power_level= 0
    power_level2= -1
    bi= 0
    fbi= 0.0
    # user input to loop the program or not
    while True:
        run_test= input( "Run again? (Y/N): ").upper()
        if( run_test=="Y"):
            run=True
            break
        elif( run_test=="N"):
            run=False
            break
        else:
            print("Invalid command!")