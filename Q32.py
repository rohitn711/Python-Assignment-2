# Question 32: Write a program to print all even numbers between 1 and 100.

print("Even numbers between 1 and 100:")
for number in range(1, 101):
    if number % 2 == 0:
        print(number, end=" ")
print()
