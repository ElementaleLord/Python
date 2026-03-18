#nested loops = A loop within another loop (outer, inner)
#               Outer loop:
#                   Inner loop:

# both ocunter shoukd be different
for x in range(3):
    for y in range(1, 10):
        # print(, end="") changes the end from new line (\n) to "" aka an empty string
        print(y, end="")
    print()
print()

rows = int(input("Enter the # of rows: "))
columbs = int(input("Enter the # of columbs: "))
symbol= input("Enter a symbol to use: ")

for x in range(rows):
    for y in range(columbs):
        if y == 0 or y == columbs-1  or x == 0 or x == rows-1:
            print(symbol, end="")
        else:
            print(" ", end="")
            
    print()
print()