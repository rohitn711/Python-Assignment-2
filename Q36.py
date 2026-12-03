# Question 36: Write a program to reverse a given integer using a while loop.

number = int(input("Enter an integer: "))

is_negative = number < 0
remaining = abs(number)
reversed_number = 0

while remaining > 0:
    last_digit = remaining % 10
    reversed_number = reversed_number * 10 + last_digit
    remaining //= 10

if is_negative:
    reversed_number = -reversed_number

print(f"The reverse of {number} is {reversed_number}.")
