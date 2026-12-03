# Question 15: Write a program to demonstrate bitwise AND, OR and XOR operators.

first_number = int(input("Enter the first integer: "))
second_number = int(input("Enter the second integer: "))

bitwise_and = first_number & second_number
bitwise_or = first_number | second_number
bitwise_xor = first_number ^ second_number

print(f"{first_number} in binary: {bin(first_number)}")
print(f"{second_number} in binary: {bin(second_number)}")
print(f"Bitwise AND ({first_number} & {second_number}) = {bitwise_and} ({bin(bitwise_and)})")
print(f"Bitwise OR  ({first_number} | {second_number}) = {bitwise_or} ({bin(bitwise_or)})")
print(f"Bitwise XOR ({first_number} ^ {second_number}) = {bitwise_xor} ({bin(bitwise_xor)})")
