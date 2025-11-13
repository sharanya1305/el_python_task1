# calculator.py (Complete and Corrected Script)

def add(x, y):
    """Adds two numbers."""
    return x + y

def subtract(x, y):
    """Subtracts the second number from the first."""
    return x - y

def multiply(x, y):
    """Multiplies two numbers."""
    return x * y

def divide(x, y):
    """Divides the first number by the second."""
    if y == 0:
        return "Error: Cannot divide by zero!"
    return x / y

# --- Main CLI Logic ---

def calculator_cli():
    print("Welcome to the Python CLI Calculator!")
    print("Key Concepts: Functions, Loops, Conditionals, CLI Interaction.")

    while True:
        print("\n---")
        print("Select operation:")
        print("1. Add (+)")
        print("2. Subtract (-)")
        print("3. Multiply (*)")
        print("4. Divide (/)")
        print("5. Exit")

        choice = input("Enter choice (1/2/3/4/5): ")

        if choice == '5':
            print("Exiting calculator. Goodbye!")
            break 

        if choice in ('1', '2', '3', '4'):
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
            except ValueError:
                print("Invalid input. Please enter valid numbers.")
                continue 

            if choice == '1':
                result = add(num1, num2)
                op_symbol = "+"
            elif choice == '2':
                result = subtract(num1, num2)
                op_symbol = "-"
            elif choice == '3':
                result = multiply(num1, num2)
                op_symbol = "*"
            elif choice == '4':
                result = divide(num1, num2)
                op_symbol = "/"
            
            print(f"\nResult: {num1} {op_symbol} {num2} = {result}")

        else:
            print("Invalid Choice. Please enter a number between 1 and 5.")

# This execution block MUST be placed at the very end and NOT indented 
# inside the function above.
if __name__ == "__main__":
    calculator_cli()