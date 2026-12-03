# Question 47: Write a program to demonstrate the use of the pass statement inside a loop.

print("Demonstrating 'pass' as a placeholder inside a loop (1 to 10):")
for number in range(1, 11):
    if number == 5:
        # Placeholder for future logic when number is 5; does nothing and continues
        pass
    else:
        print(f"Processing number: {number}")
print("Loop finished.")
