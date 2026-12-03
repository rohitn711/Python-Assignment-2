# Question 8: Write a program to swap two numbers using arithmetic operators.

first_number = int(input("Enter the first integer: "))
second_number = int(input("Enter the second integer: "))

print(f"Before swapping: first_number = {first_number}, second_number = {second_number}")

first_number = first_number + second_number
second_number = first_number - second_number
first_number = first_number - second_number

print(f"After swapping: first_number = {first_number}, second_number = {second_number}")
