# format specifiers = {:flags} format a value based on what
#                              flags are inserted

# .(number)f = round to that many decimal places (fixed point)
# :(number) = allocate that many spaces
# :03 = allocate and zero pad that many spaces
# :< = left justify
# :> = right justify
# :^ = center align
# :+ = use a plus sign to indicate positive value
# := = place sign to leftmost position
# :  = insert a space beofre positive numbers
# :, = comma separator

price1 = 3.14159
price2 = -987.65
price3 = 12.34
price4 = 100002542426292

print(f"Price 1 is ${price1:.3f}")
print(f"Price 2 is ${price2:.1f}")
print(f"Price 3 is ${price3:.2f}")
print(f"Price 1 is {price1:10}")
print(f"Price 1 is {price1:010}")
print(f"Price 1 is {price1:<}")
print(f"Price 1 is {price1:>}")
print(f"Price 1 is {price1:^}")
print(f"Price 1 is {price1:+}")
print(f"Price 1 is {price1: }")
print(f"Price 4 is {price4:,}")
print(f"Price 4 is {price4:+,.2f}")
