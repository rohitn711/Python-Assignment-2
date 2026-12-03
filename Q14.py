# Question 14: Write a program to check whether a number is divisible by both 3 and 5 using logical operators.

number = int(input("Enter an integer: "))

if number % 3 == 0 and number % 5 == 0:
    print(f"{number} is divisible by both 3 and 5.")
else:
    print(f"{number} is NOT divisible by both 3 and 5.")
