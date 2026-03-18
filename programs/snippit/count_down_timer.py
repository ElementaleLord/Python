# Python count down timer
import time
# we use import time so we can use .sleep()
# time.sleep(x) makes the programs 
# sleeps/paused for x amount of seconds

my_time = int(input("Enter the time in seconds: "))

for x in range(my_time, 0, -1):
    seconds= x % 60
    minutes= int(x / 60) % 60
    hours= int(x / 3600)
    print(f"{hours:02}:{minutes:02}:{seconds:02}")
    time.sleep(1)

print("TIMES UP!")