# p01-clicalculator

# Original code:

# def calculate(a, op, b):
# 	if op == "+":
# 		return a+b
# 	elif op == "-":
# 		return a-b
# 	elif op == "*":
# 		return a*b
# 	elif op == "/":
# 		return a/b
#   elif op == "%":
#       return a % b
#   elif op == "**":
#       return a ** b

# else:
# 		raise ValueError(f"Unknown operator: {op} ")


# adding modulo, power operators, and exponents

from datetime import datetime

OPERATIONS = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: a / b,
    "%": lambda a, b: a % b,
    "^": lambda a, b: a**b,
    "**": lambda a, b: a**b,
}


def calculate(a, op, b):
    if op not in OPERATIONS:
        raise ValueError(f"Unknown operator: {op}")
    return OPERATIONS[op](a, b)


# result = calculate(4, "+", 2)
# print(result)


# Interactive code:


def main():
    print("CLI Calculator - type 'quit' to exit")
    while True:
        user_input = input(">").strip()

        parts = user_input.split()

        if user_input.lower() == "quit":
            print("Goodbye!")
            break

        # adding history functionality
        if len(parts) == 1 and parts[0].lower() == "calculatorhistory":
            try:
                with open("calculatorhistory.txt") as f:
                    content = f.read()
                if content:
                    print(content, end="")
                else:
                    print("No history exists yet. Calculate something to start!")
            except FileNotFoundError:
                print("No history exists yet. Calculate something to start!")
            continue

        if len(parts) != 3:
            print(
                "Formatting error - please use the format: <number> <operator> <number> (e.g. 4 + 2)"
            )
            continue

        a_str, op, b_str = parts

        try:
            a = float(a_str)
            b = float(b_str)
        except ValueError:
            print("Error: to do math, you must use 2 numbers!")
            continue

        try:
            result = calculate(a, op, b)
            print(f"= {result}")
        except ZeroDivisionError:
            print("I'm sorry, Dave: mathematicians say you cannot divide by zero.")
        except ValueError as e:
            print(f"Error: {e}")

        # Saving history to a file
        timestamp = datetime.now().strftime("%Y-%m-%d-%H:%M:%S")

        with open("calculatorhistory.txt", "a") as f:
            f.write(f"[{timestamp}] {a} {op} {b} = {result}\n")


# "a" is append, adds without erasing previous entries
# \n is a new line, to make sure history is added cleanly


if __name__ == "__main__":
    main()
