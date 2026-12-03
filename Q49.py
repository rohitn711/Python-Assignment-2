# Question 49: Write a program to demonstrate the else clause of a while loop.

# Case 1: Normal completion (while condition becomes False -> else block runs)
count = 1
print("Case 1: Counting from 1 to 5 without break:")
while count <= 5:
    print(count, end=" ")
    count += 1
else:
    print("\nLoop completed normally. (while-else block executed)")

# Case 2: Early termination via break (else block is skipped)
limit = int(input("\nCase 2: Enter a number (1 to 5) to break at (or 0 to complete normally): "))
count = 1
while count <= 5:
    if count == limit:
        print(f"\nBreaking at {count}! (while-else block skipped)")
        break
    print(count, end=" ")
    count += 1
else:
    print("\nLoop completed normally. (while-else block executed)")
