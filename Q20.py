# Question 20: Write a program to evaluate expressions and demonstrate Python operator precedence.

a = int(input("Enter integer a: "))
b = int(input("Enter integer b: "))
c = int(input("Enter integer c: "))

# Multiplication (*) has higher precedence than addition (+)
expr1 = a + b * c
# Parentheses () override default precedence
expr2 = (a + b) * c
# Exponentiation (**) has higher precedence than multiplication (*) and unary minus
expr3 = a + b ** 2 * c
# Comparison (>) has higher precedence than logical 'not', 'and', 'or'
expr4 = not (a > b) or (b > c and a > 0)

print(f"\n1) {a} + {b} * {c} = {expr1}  ('*' evaluated before '+')")
print(f"2) ({a} + {b}) * {c} = {expr2}  ('()' evaluated first)")
print(f"3) {a} + {b} ** 2 * {c} = {expr3}  ('**' before '*', then '+')")
print(f"4) not ({a} > {b}) or ({b} > {c} and {a} > 0) = {expr4}  (comparisons -> 'not' -> 'and' -> 'or')")
