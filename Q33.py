# Question 33: Write a program to calculate the sum of the first N natural numbers.

n = int(input("Enter a positive integer N: "))

if n < 1:
    print("Error: Please enter a positive integer (N >= 1).")
else:
    total = 0
    for number in range(1, n + 1):
        total += number
    print(f"The sum of the first {n} natural numbers is {total}.")
