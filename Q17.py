# Question 17: Write a program to check whether a number is even or odd using a bitwise operator.

number = int(input("Enter an integer: "))

# The least significant bit (number & 1) is 0 for even numbers and 1 for odd numbers.
if (number & 1) == 0:
    print(f"{number} is an even number.")
else:
    print(f"{number} is an odd number.")
