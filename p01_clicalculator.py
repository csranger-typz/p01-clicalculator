# p01-clicalculator

# Original code:

def calculate(a, op, b):
	if op == "+":
		return a+b
	elif op == "-":
		return a-b
	elif op == "*":
		return a*b
	elif op == "/":
		return a/b
	else:
		raise ValueError(f"Unknown operator: {op} ")

#result = calculate(4, "+", 2)
#print(result)



# Interactive code:

def main():
    print("CLI Calculator - type 'quit' to exit")
    while True:
        user_input = input(">").strip()

        if user_input.lower() == "quit":
            print("Goodbye!")
            break

        parts = user_input.split()
        if len(parts) != 3:
            print("Format: <number> <operator> <number> (e.g. 4 + 2)")
            continue

        a_str, op, b_str = parts

        try:
            a = float(a_str)
            b = float(b_str)
        except ValueError:
            print("Error: both operands must be numbers.")
            continue

        try:
            result = calculate(a, op, b)
            print(f"= {result}")
        except ZeroDivisionError:
            print("Error: cannot divide by zero.")
        except ValueError as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
