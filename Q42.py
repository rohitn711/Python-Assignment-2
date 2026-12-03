# Question 42: Write a program to print the following number pattern using nested loops: 1 / 12 / 123 / 1234 / 12345.

rows = 5
for row in range(1, rows + 1):
    for col in range(1, row + 1):
        print(col, end="")
    print()
