#!/usr/bin/env python3
"""Simple calculator script."""

import operator

OPERATIONS = {
    "+": (operator.add, "Addition"),
    "-": (operator.sub, "Subtraction"),
    "*": (operator.mul, "Multiplication"),
    "/": (operator.truediv, "Division"),
    "%": (operator.mod, "Modulo"),
    "^": (operator.pow, "Power"),
}


def prompt_number(message: str) -> float:
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Invalid number. Please enter a valid numeric value.")


def prompt_operation() -> str:
    print("\nChoose an operation:")
    for symbol, (_, label) in OPERATIONS.items():
        print(f"  {symbol} — {label}")

    while True:
        choice = input("Enter operation symbol: ").strip()
        if choice in OPERATIONS:
            return choice
        print("Invalid operation. Please choose one of the listed symbols.")


def main() -> None:
    print("Simple Calculator")
    print("Type Ctrl+C or Ctrl+D to exit.\n")

    try:
        while True:
            a = prompt_number("Enter the first number: ")
            op = prompt_operation()
            b = prompt_number("Enter the second number: ")

            func, label = OPERATIONS[op]
            try:
                result = func(a, b)
            except ZeroDivisionError:
                print("Error: Division by zero is not allowed.\n")
                continue

            print(f"\n{label}: {a} {op} {b} = {result}\n")
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")


if __name__ == "__main__":
    main()
