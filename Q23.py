# Question 23: Write a program to find the greatest among two numbers.

first_number = float(input("Enter the first number: "))
second_number = float(input("Enter the second number: "))

if first_number > second_number:
    print(f"{first_number} is greater than {second_number}.")
elif second_number > first_number:
    print(f"{second_number} is greater than {first_number}.")
else:
    print(f"Both numbers are equal ({first_number}).")
