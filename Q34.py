# Question 34: Write a program to calculate the factorial of a given number using a loop.

number = int(input("Enter a non-negative integer: "))

if number < 0:
    print("Error: Factorial is not defined for negative numbers.")
else:
    factorial = 1
    for i in range(1, number + 1):
        factorial *= i
    print(f"The factorial of {number} ({number}!) is {factorial}.")
