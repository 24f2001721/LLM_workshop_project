def main():
    import sys
    from calculator.core import Calculator

    calculator = Calculator()

    print("Welcome to the Vibe Calculator!")
    print("Available operations: add, subtract, multiply, divide")
    print("Type 'exit' to quit.")

    while True:
        user_input = input("Enter operation and two numbers (e.g., add 1 2): ")
        if user_input.lower() == 'exit':
            print("Exiting the calculator. Goodbye!")
            break

        parts = user_input.split()
        if len(parts) != 3:
            print("Invalid input. Please enter an operation followed by two numbers.")
            continue

        operation, num1, num2 = parts
        try:
            num1 = float(num1)
            num2 = float(num2)
        except ValueError:
            print("Please enter valid numbers.")
            continue

        if operation == 'add':
            result = calculator.add(num1, num2)
        elif operation == 'subtract':
            result = calculator.subtract(num1, num2)
        elif operation == 'multiply':
            result = calculator.multiply(num1, num2)
        elif operation == 'divide':
            result = calculator.divide(num1, num2)
        else:
            print("Unknown operation. Please try again.")
            continue

        print(f"Result: {result}")