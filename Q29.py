# Question 29: Write a program to check whether a number is divisible by 5 and 11.

number = int(input("Enter an integer: "))

if number % 5 == 0 and number % 11 == 0:
    print(f"{number} is divisible by both 5 and 11.")
else:
    print(f"{number} is NOT divisible by both 5 and 11.")
