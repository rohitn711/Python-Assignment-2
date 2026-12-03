# Question 10: Write a program to calculate the sum of the digits of a two-digit number.

number = int(input("Enter a two-digit integer: "))
abs_number = abs(number)

if 10 <= abs_number <= 99:
    tens_digit = abs_number // 10
    ones_digit = abs_number % 10
    digit_sum = tens_digit + ones_digit
    print(f"Digits: {tens_digit} and {ones_digit}")
    print(f"Sum of the digits of {number} is {digit_sum}")
else:
    print("Invalid input: Please enter a valid two-digit number (10 to 99 or -99 to -10).")
