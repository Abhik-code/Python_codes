rows = int(input("Enter the number of rows: "))
symbol = input("Enter the symbol you want to use: ")

for y in range(1,rows+1):
    space = int((rows) - y)
    print(" "* space + symbol*(2*y - 1))
    