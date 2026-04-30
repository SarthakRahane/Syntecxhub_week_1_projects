#   Syntecxhub Internship - Week 1, Project 1
#   Simple Calculator


def add(a, b):
    """Return the sum of a and b."""
    return a + b

def subtract(a, b):
    """Return the difference of a and b."""
    return a - b

def multiply(a, b):
    """Return the product of a and b."""
    return a * b

def divide(a, b):
    """Return the division of a by b. Handles divide-by-zero."""
    if b == 0:
        raise ValueError("Error: Division by zero is not allowed.")
    return a / b

def calculate(a, operator, b):
    """Route to the correct operation based on operator symbol."""
    operations = {
        '+': add,
        '-': subtract,
        '*': multiply,
        'x': multiply,
        '/': divide,
        '÷': divide,
    }
    if operator not in operations:
        raise ValueError(f"Error: Unsupported operator '{operator}'. Use +, -, *, /")
    return operations[operator](a, b)

def get_number(prompt):
    """Prompt the user until a valid number is entered."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  ⚠  Invalid input. Please enter a numeric value.")

def get_operator():
    """Prompt the user until a valid operator is entered."""
    valid = {'+', '-', '*', 'x', '/', '÷'}
    while True:
        op = input("  Enter operator (+, -, *, /): ").strip()
        if op in valid:
            return op
        print("  ⚠  Invalid operator. Choose from +, -, *, /")

def format_result(a, operator, b, result):
    """Format the equation and result for display."""
    display_op = {'x': '×', '÷': '÷'}.get(operator, operator)
    # Show integers without decimals when possible
    a_str = int(a) if a == int(a) else a
    b_str = int(b) if b == int(b) else b
    r_str = int(result) if result == int(result) else round(result, 6)
    return f"  {a_str} {display_op} {b_str} = {r_str}"

def show_menu():
    """Display the main menu."""
    print("\n" + "=" * 40)
    print("        SIMPLE CALCULATOR")
    print("=" * 40)
    print("  [1] Perform a Calculation")
    print("  [2] Clear / Reset")
    print("  [3] Exit")
    print("=" * 40)

def main():
    """Main loop for the calculator."""
    history = []          # stores previous results for display
    last_result = None    # tracks last result (for chaining, optional)

    print("\n  Welcome to the Syntecxhub Simple Calculator!")

    while True:
        show_menu()

        if history:
            print(f"  Last result: {history[-1]}")

        choice = input("  Choose an option (1/2/3): ").strip()

        if choice == '1':
            print("\n  --- New Calculation ---")
            a = get_number("  Enter first number : ")
            op = get_operator()
            b = get_number("  Enter second number: ")

            try:
                result = calculate(a, op, b)
                output = format_result(a, op, b, result)
                print(f"\n  ✅ Result → {output}")
                history.append(output.strip())
                last_result = result
            except ValueError as e:
                print(f"\n  ❌ {e}")

        elif choice == '2':
            history.clear()
            last_result = None
            print("\n  🔄 Calculator cleared!")

        elif choice == '3':
            print("\n  👋 Thank you for using the calculator. Goodbye!\n")
            break

        else:
            print("\n  ⚠  Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()
