#Random numbers
import random

#print(help(random)) #used to see methods from the random module
low= 1
high= 100
options= ("rock", "scissors", "paper")
cards= ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]

# random.randint(x,y) used to generate a random numbers in the range xy
num= random.randint(1, 6)
num2= random.randint(1, 20)
num3= random.randint(low, high)

print(f"{num} | {num2} | {num3}")

# random.random() gives a random float
print(random.random())

# random.choice(x()) gives a random element from topple x()
option= random.choice(options)
print(option)

# random.shuffle(x[]) shuffles a sequence
random.shuffle(cards)
print(cards)