# indexing = accessing elements of a sequence using [] (indexing operator)
#            [start : end : step]
# starting index is inclusive the ending inde is exclusive

credit_number= "1234-5678-9012-3456"

print("Starting index:")
print(credit_number[0])

print(credit_number[0:4])
#ouputs "1234" excluding the "-" as the ending index is exclusive
# can also be written as print(credit_number[:4]) as python in 
# this example automatically assumes the starting point is the 0 index

print ("Ending index:")
print(credit_number[5:9])
#outputs "5678" as the starting index is 5 not 0 italso stops
# at index 8 bc the ending index is exclusive and doesnt add index 9

print(credit_number[5:])
# outputs "5678-9012-3456" as python assumes that you need 
# everything from the starting index to th end of the string

print("Negative index")
print(credit_number[-1])
# counts backwards in the index so this outputs the last
# char in the str "6"

print("Step field:")
print(credit_number[::2])
# outputs all the strings as with [::] python assumes
# the starting index is 0 and the ending index the end of the string
# the 2 at the end changes the output to only display every second index
# the ouput is "13-6891-46"

print(credit_number[::3])
# outputs "146-136" as it only displays every third index

print("Last digits:")
last_digits = credit_number[-4:]
print(f"XXXX-XXXX-XXXX-{last_digits}")

print("Reversing a string:")
credit_number = credit_number[::-1]
#reverses the string by settings the step as -1
print(credit_number)