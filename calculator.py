import operator

# --------------------------------------------------------
# 1. TOKENIZER: Breaks the input string into a list of tokens
# --------------------------------------------------------
def tokenize(expression):
    """
    Converts an arithmetic string expression into a list of number and operator tokens.
    Handles multi-digit numbers, decimals, and removes whitespace.
    """
    # Remove all whitespace from the expression for easier parsing
    expression = expression.replace(" ", "")
    tokens = []
    current_number = ""
    # Define all valid arithmetic operators and parentheses
    operators = ['+', '-', '*', '/', '(', ')']

    for i, char in enumerate(expression):
        if char.isdigit() or char == '.':
            # Accumulate digits and the decimal point into current_number
            current_number += char
        elif char in operators:
            # If we were accumulating a number, add it to tokens first (FLUSH)
            if current_number:
                tokens.append(current_number)
                current_number = ""
            
            # Handle unary minus sign (e.g., -5 or 2 * -5). 
            # A minus is unary if it is at the start, or immediately after '('
            is_unary = False
            if char == '-':
                if i == 0 or expression[i-1] == '(':
                    is_unary = True
                # Special check for a minus after an operator (e.g., 2*-5)
                elif expression[i-1] in ['+', '-', '*', '/']:
                    is_unary = True

            if is_unary:
                # Treat unary minus as part of the number that follows.
                # Do not append '-' as a separate token yet, just reset the number accumulator.
                current_number = '-'
            else:
                # Regular operator (e.g., subtraction, addition)
                tokens.append(char)
        else:
            # Raise an error for any unexpected characters
            raise ValueError(f"Invalid character in expression: {char}")

    # After the loop, if current_number is not empty, add the final token
    if current_number:
        tokens.append(current_number)

    return tokens

# --------------------------------------------------------
# 2. SHUNTING-YARD ALGORITHM (RPN Conversion)
# --------------------------------------------------------
def shunting_yard(tokens):
    """
    Converts a list of infix tokens (e.g., 2 + 3 * 4) to Reverse Polish Notation (RPN).
    This handles operator precedence using a stack.
    """
    output_queue = []
    operator_stack = []

    # Defines precedence: higher number means higher priority
    precedence = {'+': 1, '-': 1, '*': 2, '/': 2, '(': 0}

    for token in tokens:
        if token.replace('-', '', 1).replace('.', '', 1).isdigit():
            # If token is a number, push it directly to the output queue
            output_queue.append(float(token))
        
        elif token == '(':
            # If token is '(', push it onto the operator stack
            operator_stack.append(token)
            
        elif token == ')':
            # If token is ')', pop operators from stack to output until '(' is found
            while operator_stack and operator_stack[-1] != '(':
                output_queue.append(operator_stack.pop())
            
            if operator_stack and operator_stack[-1] == '(':
                # Pop the '(' from the stack (but not to the output)
                operator_stack.pop()
            else:
                raise ValueError("Mismatched parentheses (missing '(')")
                
        elif token in precedence:
            # Token is an operator
            current_prec = precedence[token]
            
            # While there are operators on the stack with higher or equal precedence,
            # pop them to the output queue.
            while (operator_stack and operator_stack[-1] != '(' and 
                   precedence[operator_stack[-1]] >= current_prec):
                output_queue.append(operator_stack.pop())
                
            # Then push the current operator onto the stack
            operator_stack.append(token)
            
        else:
            raise ValueError(f"Unknown token: {token}")

    # After processing all tokens, pop remaining operators from the stack to the output
    while operator_stack:
        op = operator_stack.pop()
        if op == '(':
            raise ValueError("Mismatched parentheses (missing ')')")
        output_queue.append(op)

    return output_queue
# 

# --------------------------------------------------------
# 3. RPN EVALUATION: Calculates the final result
# --------------------------------------------------------
def evaluate_rpn(rpn_tokens):
    """
    Evaluates the expression in Reverse Polish Notation using a stack.
    """
    stack = []
    # Map operator symbols to their corresponding Python functions
    op_map = {
        '+': operator.add,
        '-': operator.sub,
        '*': operator.mul,
        '/': operator.truediv
    }

    for token in rpn_tokens:
        if isinstance(token, float):
            # If the token is a number, push it onto the stack
            stack.append(token)
        elif token in op_map:
            # If the token is an operator, pop the last two operands
            if len(stack) < 2:
                raise ValueError("Invalid RPN expression: not enough operands.")
                
            # NOTE: Order is crucial: second operand (b) is popped first
            b = stack.pop()
            a = stack.pop()
            
            # Perform the calculation
            func = op_map[token]
            if token == '/' and b == 0:
                raise ZeroDivisionError("Cannot divide by zero.")
                
            result = func(a, b)
            
            # Push the result back onto the stack
            stack.append(result)
        else:
            # This should ideally not happen if RPN conversion was correct
            raise ValueError(f"Unknown RPN token: {token}")

    # The final result is the only item left on the stack
    if len(stack) != 1:
        raise ValueError("Invalid RPN expression: too many operands left.")
        
    return stack[0]
    
# --------------------------------------------------------
# 4. MAIN CALCULATOR LOOP
# --------------------------------------------------------
def calculator():
    """
    Main function to run the interactive command-line calculator.
    """
    print("Welcome to the Python Calculator (No built-in eval).")
    print("Type 'quit' or 'exit' to end the program.")

    while True:
        try:
            expression = input("Enter expression: ")
            
            if expression.lower() in ['quit', 'exit']:
                print("Goodbye!")
                break

            if not expression:
                continue

            # Step 1: Tokenization (string -> list of tokens)
            tokens = tokenize(expression)
            
            # Step 2: Shunting-Yard (infix tokens -> RPN tokens)
            rpn_tokens = shunting_yard(tokens)
            
            # Step 3: RPN Evaluation (RPN tokens -> final number)
            result = evaluate_rpn(rpn_tokens)

            # Step 4: Output the result
            print(f"Result: {result}")

        except ValueError as e:
            print(f"ERROR (Syntax): {e}")
        except ZeroDivisionError as e:
            print(f"ERROR (Math): {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    # The program starts execution here
    calculator()