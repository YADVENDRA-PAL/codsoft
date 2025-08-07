# CALCULATOR

#!/usr/bin/env python3
"""
calculator.py – a tiny CLI calculator
"""

def main():
    print("=== Simple Calculator ===")
    try:
        num1 = float(input("Enter first number : "))
        op   = input("Enter operation (+  -  *  /  ^) : ").strip()
        num2 = float(input("Enter second number: "))

        if op == '+':
            result = num1 + num2
        elif op == '-':
            result = num1 - num2
        elif op == '*':
            result = num1 * num2
        elif op == '/':
            if num2 == 0:
                print("❌  Division by zero is undefined.")
                return
            result = num1 / num2
        elif op == '^':
            result = num1 ** num2
        else:
            print("❌  Unsupported operator.")
            return

        print(f"Result: {result}")
    except ValueError:
        print("❌  Please enter valid numbers.")

if __name__ == "__main__":
    main()