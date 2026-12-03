# Question 4: Write a program to demonstrate all compound assignment operators.

initial_value = int(input("Enter an integer starting value: "))

num = initial_value
print(f"Initial value: num = {num}")

num += 5
print(f"After num += 5: {num}")

num -= 3
print(f"After num -= 3: {num}")

num *= 4
print(f"After num *= 4: {num}")

num //= 2
print(f"After num //= 2: {num}")

num %= 7
print(f"After num %= 7: {num}")

num **= 3
print(f"After num **= 3: {num}")

float_num = float(num)
float_num /= 2
print(f"After float_num /= 2: {float_num}")

# Bitwise compound assignment operators (work on integers)
bit_num = initial_value
print(f"\nBitwise compound assignments starting from bit_num = {bit_num}:")

bit_num &= 15
print(f"After bit_num &= 15: {bit_num}")

bit_num |= 8
print(f"After bit_num |= 8: {bit_num}")

bit_num ^= 3
print(f"After bit_num ^= 3: {bit_num}")

bit_num <<= 2
print(f"After bit_num <<= 2: {bit_num}")

bit_num >>= 1
print(f"After bit_num >>= 1: {bit_num}")
