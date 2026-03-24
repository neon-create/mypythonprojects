def add(n1, n2):
    return n1 + n2
def subtraction(n1, n2):
    return n1 - n2
def multiplication(n1, n2):
    return n1 * n2
def division(n1, n2):
    return n1 / n2

n1 = int(input("Enter first number: "))
n2 = int(input("Enter second number: "))
operation = input("Pick operation from this list (+,-,*,/): ")

if operation == "+":
    answer = add(n1,n2)
elif operation == "-":
    answer = subtraction(n1,n2)
elif operation == "*":
    answer = multiplication(n1,n2)
elif operation == "/":
    answer = division(n1,n2)

print(f"{n1} {operation} {n2}={answer}")