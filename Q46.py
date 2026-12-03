# Question 46: Write a program to print numbers from 1 to 20 while skipping multiples of 3 using continue.

print("Numbers from 1 to 20 (excluding multiples of 3):")
for number in range(1, 21):
    if number % 3 == 0:
        continue
    print(number, end=" ")
print()
