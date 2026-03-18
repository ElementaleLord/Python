# for loops = execute a block of code a fixed number of times.
#             You can iterate over a range, string, sequence, etc.

print("Counting to a number:")
# if we want to count to ten we do this
for x in range(1,11):
    # we put 11 in the exit field bc its exclusive
    # while the starting field is incusive
    print(x)

print("Reverse count:")
# to count in reverse you incapsulate the range() with reversed()
# range() also can have a step value
for x in reversed(range(1,11,2)):
    print(x)

print("Iterate on strings:")
credit_card= "1234-5678-9012-3456"
#you can iterate the for loop on strings
for x in credit_card:
    print(x)
    
print("Countinue and Break:")
#can be used in while loops too

for x in  range(1,21):
    if x == 13:
        #coutinue skips an iteration of the loop
        continue
    else:
        print(x)

for x in range(1,21):
    if x == 13:
        #break escapes the loop entirely
        break
    else:
        print(x)