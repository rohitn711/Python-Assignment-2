# Question 24: Write a program to find the greatest among three numbers.

first_number = float(input("Enter the first number: "))
second_number = float(input("Enter the second number: "))
third_number = float(input("Enter the third number: "))

if first_number >= second_number and first_number >= third_number:
    greatest = first_number
elif second_number >= first_number and second_number >= third_number:
    greatest = second_number
else:
    greatest = third_number

print(f"The greatest among {first_number}, {second_number}, and {third_number} is {greatest}.")
