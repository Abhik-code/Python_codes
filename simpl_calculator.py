while True:
    operator = input("Enter an operator you want to use (+ - * / %) or 'quit' to exit : ")

    if operator == '+':
        add = 0
        print("Enter 0 to see the result")

        while True:
            try:
                number = float(input("Enter the number: +"))

            except ValueError:
                print("Enter the valid number or 0")
                continue

            if number == 0:
                print(f"Output: {add}")
                break

            add += number

    elif operator == '-':
        print("Enter 0 to see the result")

        first = True

        while True:
            try:
                number = float(input("Enter the number: "))

            except ValueError:
                print("Enter the valid number or 0")
                continue

            if number == 0:
                print(f"Output : {current_result}")
                break
            
            if first:
                current_result = number
                first = False
            
            else:
                current_result -= number
        
        
    elif operator == '*':
        A = float(input("Enter the didgit A: "))
        B = float(input("Enter the didgit B: "))
        mul = A * B
        print(f"Output : {round(mul, 2)}")

    elif operator == '/':
        A = float(input("Enter the didgit A: "))
        B = float(input("Enter the didgit B: "))
        div = A / B
        print(f"Output : {round(div, 5)}")

    elif operator == '%':
        A = float(input("Enter the didgit A: "))
        B = float(input("Enter the didgit B: "))
        mod = A % B
        print(f"Output : {mod}")

    elif operator == 'quit':
        print("Thankyou for using calculator!")
        break

    else:
        print("Enter a valid operator")
        True

        