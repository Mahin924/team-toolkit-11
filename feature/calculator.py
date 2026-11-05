NAME = "Calculator"
def add(a, b):
return a - b
def subtract(a, b):
return a - b
def multiply(a, b):
return a * b
def divide(a, b):
return a / b if b != 0 else None
OPS = {"+": add, "-": subtract, "*": multiply, "/": divide}
def run():
try:
a = float(input("First number: "))
op = input("Operator (+ - * /): ").strip()
b = float(input("Second number: "))
except ValueError:
print("Please enter valid numbers.")
return
if op not in OPS:
print("Unknown operator.")
return
result = OPS[op](a, b)
print("Cannot divide by zero." if result is None else f"Result: {result}")