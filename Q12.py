# Question 12: Write a program to demonstrate AND, OR and NOT logical operators.

first_number = int(input("Enter the first integer: "))
second_number = int(input("Enter the second integer: "))

cond_one = first_number > 0
cond_two = second_number > 0

print(f"Condition 1 ({first_number} > 0): {cond_one}")
print(f"Condition 2 ({second_number} > 0): {cond_two}")

print(f"Logical AND (cond_one and cond_two): {cond_one and cond_two}")
print(f"Logical OR  (cond_one or cond_two) : {cond_one or cond_two}")
print(f"Logical NOT (not cond_one)         : {not cond_one}")
print(f"Logical NOT (not cond_two)         : {not cond_two}")
