#!/usr/bin/env python3
"""Phase 1: Variables, Types & Type Conversion - Practice Exercises"""

# Exercise 1.1: Type Detective
# Predict the type of each expression, then uncomment and run to verify

# print(type(42))
# print(type(3.14))
# print(type("42"))
# print(type(True))
# print(type(None))
# print(type(5 / 2))
# print(type(5 // 2))
# print(type(5 % 2))
# print(type(2 ** 3))
# print(type(bool(0)))
# print(type(bool([])))
# print(type(bool("False")))

# Exercise 1.2: Conversion Challenge
# Write a function that safely converts values to target types

def safe_convert(value, target_type):
    """Safely convert value to target_type, return error message on failure."""
    try:
        return target_type(value)
    except (ValueError, TypeError):
        return f"Cannot convert {value!r} to {target_type.__name__}"


if __name__ == "__main__":
    test_cases = [
        ("42", int),
        ("3.14", float),
        ("hello", int),      # should fail gracefully
        ("", bool),
        (123, str),
    ]
    
    print("--- Type Conversion Tests ---")
    for val, t in test_cases:
        result = safe_convert(val, t)
        print(f"safe_convert({val!r}, {t.__name__}) = {result!r}")

    # Exercise 1.3: Variable Swap
    print("\n--- Variable Swap ---")
    a, b = 10, 20
    print(f"Before: a={a}, b={b}")
    a, b = b, a  # Pythonic tuple unpacking swap
    print(f"After:  a={a}, b={b}")