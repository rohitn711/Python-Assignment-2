# Question 1: Write a program to perform addition, subtraction, multiplication and division on two numbers.

first_number = float(input("Enter the first number: "))
second_number = float(input("Enter the second number: "))

addition = first_number + second_number
subtraction = first_number - second_number
multiplication = first_number * second_number

print(f"Addition: {first_number} + {second_number} = {addition}")
print(f"Subtraction: {first_number} - {second_number} = {subtraction}")
print(f"Multiplication: {first_number} * {second_number} = {multiplication}")

if second_number != 0:
    division = first_number / second_number
    print(f"Division: {first_number} / {second_number} = {division}")
else:
    print("Division: Cannot divide by zero.")
