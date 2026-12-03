# Question 35: Write a program to print the multiplication table of a given number.

number = int(input("Enter an integer to display its multiplication table: "))

print(f"\nMultiplication table of {number}:")
for multiplier in range(1, 11):
    print(f"{number} x {multiplier:2} = {number * multiplier}")
