def get_number(prompt):
    """Handles repeated input until a valid float is entered."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a numerical value.")

def perform_continuous_operation(operator):
    """Handles continuous arithmetic (+, -, *, /) until the user enters 0."""
    
    # 1. Initialization and First Input
    if operator == '+':
        current_result = 0.0
        print("\n--- Starting Addition. Enter 0 to finish. ---")
    elif operator == '-':
        current_result = get_number("Enter starting number: ")
        print(f"\n--- Starting Subtraction from {current_result}. Enter 0 to finish. ---")
    elif operator == '*' or operator == '/':
        current_result = get_number("Enter starting number: ")
        print(f"\n--- Starting {operator} from {current_result}. Enter 0 to finish. ---")
    else:
        current_result = 0.0
    
    # 2. Continuous Loop
    while True:
        try:
            # The prompt is customized based on the current operation
            if operator == '+':
                user_input = input(f"Current Total is {current_result}. Add: ")
            elif operator == '-':
                user_input = input(f"Current Total is {current_result}. Subtract: ")
            elif operator == '*':
                user_input = input(f"Current Total is {current_result}. Multiply by: ")
            elif operator == '/':
                user_input = input(f"Current Total is {current_result}. Divide by: ")
            else: 
                return current_result 

            number = float(user_input)
            
        except ValueError:
            print("Invalid input. Please enter a valid number or 0.")
            continue

        # 3. Check the exit condition
        if number == 0:
            print(f"--- Final Result: {round(current_result, 5)} ---")
            return
        
        # 4. Perform the Calculation (Using the current_result and the new number)
        if operator == '+':
            current_result += number
        elif operator == '-':
            current_result -= number
        elif operator == '*':
            current_result *= number
        elif operator == '/':
            if number == 0:
                print("Error: Cannot divide by zero. Please enter a different number.")
                continue
            current_result /= number
        
        # Display running total
        print(f"Running Total: {round(current_result, 5)}")


def calculator():
    print("Operations: +, -, *, /, %, 'quit'")
    
    while True:
        operator = input("\nEnter operation (+ - * / %) or 'quit' to exit: ")
        
        if operator.lower() == 'quit':
            print("Thank you for using the calculator!")
            break

        if operator in ['+', '-', '*', '/']:
            # Handle continuous operations
            perform_continuous_operation(operator)

        elif operator == '%':
            # Handle modulo operation (two inputs only)
            print("\n--- Modulo (%) Operation ---")
            A = get_number("Enter number A: ")
            B = get_number("Enter number B (divisor): ")
            
            try:
                if B == 0:
                    raise ZeroDivisionError("Cannot use zero as a divisor for modulo.")
                mod = A % B
                print(f"Output: {mod}")
            except ZeroDivisionError as e:
                print(f"ERROR: {e}")

        else:
            print("Enter a valid operator (+, -, *, /, %) or 'quit'.")

if __name__ == "__main__":
    calculator()