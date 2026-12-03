# Question 2: Write a program to demonstrate floor division and modulus operators.

dividend = int(input("Enter the dividend (integer): "))
divisor = int(input("Enter the divisor (non-zero integer): "))

if divisor == 0:
    print("Error: Divisor cannot be zero for floor division or modulus.")
else:
    quotient = dividend // divisor
    remainder = dividend % divisor
    print(f"Floor division ({dividend} // {divisor}) = {quotient}")
    print(f"Modulus ({dividend} % {divisor}) = {remainder}")
