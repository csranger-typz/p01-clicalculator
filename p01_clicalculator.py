# p01-clicalculator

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

result = calculate(4, "+", 2)
print(result)

