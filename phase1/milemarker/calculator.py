#!/usr/bin/env python3
"""Phase 1 Milemarker: Interactive Calculator

Requirements:
- Menu loop runs until user chooses Exit
- Handles +, -, *, /, %, ** (power)
- Validates numeric input (re-prompt on bad input)
- Shows calculation history this session
- Clean, organized code with functions and comments
"""

def get_number(prompt: str) -> float:
    """Get a valid number from user (int or float)."""
    while True:
        val = input(prompt).strip()
        if not val:
            print("Input required. Enter a number.")
            continue
        try:
            return float(val)
        except ValueError:
            print(f"'{val}' is not a valid number. Try again.")


def get_operator() -> str:
    """Get a valid operator from user."""
    valid = ["+", "-", "*", "/", "%", "**"]
    while True:
        op = input("Operator (+ - * / % **): ").strip()
        if op in valid:
            return op
        print(f"Invalid. Choose from: {valid}")


def calculate(a: float, op: str, b: float) -> float | str:
    """Perform calculation. Return result or error message."""
    try:
        if op == "+":
            return a + b
        elif op == "-":
            return a - b
        elif op == "*":
            return a * b
        elif op == "/":
            if b == 0:
                return "Error: Division by zero"
            return a / b
        elif op == "%":
            if b == 0:
                return "Error: Modulo by zero"
            return a % b
        elif op == "**":
            return a ** b
    except OverflowError:
        return "Error: Result too large"
    return "Error: Unknown operator"


def print_history(history: list) -> None:
    """Display calculation history."""
    if not history:
        print("  (no calculations yet)")
        return
    print("\n--- History ---")
    for i, (a, op, b, result) in enumerate(history, 1):
        print(f"  {i}. {a} {op} {b} = {result}")
    print()


def main() -> None:
    """Main calculator loop."""
    history = []
    print("=== Interactive Calculator ===")
    print("Commands: 'history', 'clear', 'exit'")
    
    while True:
        print("\n--- New Calculation ---")
        user_input = input("First number (or command): ").strip().lower()
        
        if user_input in ("exit", "quit", "q"):
            print("Goodbye!")
            break
        elif user_input == "history":
            print_history(history)
            continue
        elif user_input == "clear":
            history.clear()
            print("History cleared.")
            continue
        
        # Try to parse first number
        try:
            a = float(user_input)
        except ValueError:
            print(f"'{user_input}' is not a valid number or command.")
            continue
        
        op = get_operator()
        b = get_number("Second number: ")
        
        result = calculate(a, op, b)
        print(f"\nResult: {a} {op} {b} = {result}")
        
        # Store in history (only successful calculations)
        if isinstance(result, (int, float)):
            history.append((a, op, b, result))


if __name__ == "__main__":
    main()