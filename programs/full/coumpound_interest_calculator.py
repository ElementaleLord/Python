# Python coumpound interest calculator
# A = P(1 + r/n)^t
# A= final amount   P= initial principal balance
# r= interest rate  t= number of time periods elapsed

principle = 0
rate = 0
time = 0

while True:
    principle = int(input("Enter a principle ammount: "))
    if principle < 0:
        print("Principle can't be < 0")
    else:
        break
        
while True:
    rate = float(input("Enter an interest rate: "))
    if rate < 0:
        print("rate can't be < 0")
    else:
        break
        
while True:
    time = int(input("Enter an ammount of years: "))
    if time < 0:
        print("time can't be < 0")
    else:
        break

total = principle * pow((1 + rate/100),time)

print(f"Blance after {time} year/s: ${total:.2f}")