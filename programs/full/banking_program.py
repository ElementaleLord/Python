# Python banking program

# Personal attempt
#def showBalance(balance):
#    print(f"Your balance is {balance}")

#def deposit():
#    cash= int(input("Enter amount to deposit: "))
#    return cash

#def withdraw():
#    draw= int(input(f"Enter amount to withdraw: "))
#    return draw
#running= True
#balance= 0.0
#while (running):
#    print("1. show balance")
#    print("2. deposit $")
#    print("3. withdraw $")
#    print("0. to quit program")
#    choice= int(input("Your choice: "))
#    if choice is 1:
#        showBalance(balance)
#    elif choice is 2:
#        balance+= deposit()
#    elif choice is 3:
#        balance-= withdraw()
#    elif choice is 0:
#        running= False
#    else:
#        print("Invalid Choice !")

def show_balance(balance):
    print(f"Your balance is ${balance:.2f}")
def deposit():
    amount= float(input("Enter an amount to be deposited: "))
    if amount < 0:
       print("That is NOT a valid amount!")
       return 0
    else:
        return amount
def withdraw(balance):
    amount= float(input("Enter an amount to be withdrawn: "))
    if amount < 0:
       print("Amount must be greater than zero!")
       return 0
    elif amount > balance:
       print("Insufficient Funds!")
       return 0
    else:
        return amount
def main():
    balance= 0
    is_running= True

    while(is_running):
        print("***************")
        print("Banking Program")
        print("***************")
        print("1.Show Balance")
        print("2.Deposit")
        print("3.Withdraw")
        print("4.Exit")
        print("***************")
        
        choice= input("Enter your choice (1-4): ")
        print("***************")
        
        if choice == '1':
            show_balance(balance)
        elif choice == '2':
            balance+= deposit()
        elif choice == '3':
            balance-= withdraw(balance)
        elif choice == '4':
            is_running= False
        else:
            print("That is NOT a valid choice!")
            print("***************")
    
    print("Thank you! Have a nice day.")
    print("***************")

if __name__ == '__main__':
    main()