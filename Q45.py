# Question 45: Write a program to demonstrate the use of the break statement in a loop.

target = int(input("Enter a number between 1 and 20 to stop the loop at: "))

print("Iterating from 1 to 20:")
for number in range(1, 21):
    if number == target:
        print(f"Target {target} found! Breaking out of the loop.")
        break
    print(number, end=" ")
else:
    print(f"\nLoop completed without encountering {target}.")
