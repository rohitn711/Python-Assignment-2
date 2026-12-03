# Question 37: Write a program to count the number of digits in a given integer.

number = int(input("Enter an integer: "))

if number == 0:
    digit_count = 1
else:
    remaining = abs(number)
    digit_count = 0
    while remaining > 0:
        digit_count += 1
        remaining //= 10

print(f"The number of digits in {number} is {digit_count}.")
