# Question 7: Write a program to calculate the result of an arithmetic expression using multiple operators.

a = float(input("Enter value for a: "))
b = float(input("Enter value for b: "))
c = float(input("Enter value for c: "))
d = float(input("Enter value for d (non-zero): "))

if d == 0:
    print("Error: 'd' cannot be zero because the expression divides by d.")
else:
    # Expression using parentheses, exponentiation, multiplication, division, addition, and subtraction
    result = (a + b) * c - (a ** 2) / d + (b % 5)
    print(f"Expression: ({a} + {b}) * {c} - ({a} ** 2) / {d} + ({b} % 5)")
    print(f"Result = {result}")
