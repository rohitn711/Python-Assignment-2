# Question 44: Write a program to print all pairs of numbers from 1 to 5 using nested loops.

print("All pairs of numbers from 1 to 5:")
for first in range(1, 6):
    for second in range(1, 6):
        print(f"({first}, {second})", end=" ")
    print()
