# Question 3: Write a program to calculate the remainder without using the modulus operator.

dividend = int(input("Enter the dividend (integer): "))
divisor = int(input("Enter the divisor (non-zero integer): "))

if divisor == 0:
    print("Error: Divisor cannot be zero.")
else:
    # Remainder using floor division: dividend = (dividend // divisor) * divisor + remainder
    remainder = dividend - (dividend // divisor) * divisor
    print(f"Remainder of {dividend} divided by {divisor} is {remainder}")
