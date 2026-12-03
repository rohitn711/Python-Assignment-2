# Question 16: Write a program to demonstrate left-shift and right-shift operators.

number = int(input("Enter an integer: "))
shift_bits = int(input("Enter the number of bit positions to shift (non-negative integer): "))

if shift_bits < 0:
    print("Error: Shift count cannot be negative.")
else:
    left_shifted = number << shift_bits
    right_shifted = number >> shift_bits

    print(f"Original number: {number} ({bin(number)})")
    print(f"Left shift  ({number} << {shift_bits}) = {left_shifted} ({bin(left_shifted)})")
    print(f"Right shift ({number} >> {shift_bits}) = {right_shifted} ({bin(right_shifted)})")
