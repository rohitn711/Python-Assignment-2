# Question 13: Write a program to check whether a number lies between 10 and 100 using logical operators.

number = float(input("Enter a number: "))

if number >= 10 and number <= 100:
    print(f"{number} lies between 10 and 100 (inclusive).")
else:
    print(f"{number} does NOT lie between 10 and 100.")
