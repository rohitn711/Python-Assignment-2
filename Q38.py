# Question 38: Write a program to calculate the sum of digits of a given number.

number = int(input("Enter an integer: "))

remaining = abs(number)
digit_sum = 0

while remaining > 0:
    digit_sum += remaining % 10
    remaining //= 10

print(f"The sum of digits of {number} is {digit_sum}.")
