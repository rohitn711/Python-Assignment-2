# Question 41: Write a program to print the following pattern using nested loops: * / ** / *** / **** / *****.

rows = 5
for row in range(1, rows + 1):
    for col in range(row):
        print("*", end="")
    print()
