# Question 48: Write a program to demonstrate the else clause of a for loop.

numbers = [2, 4, 6, 8, 10]

# Case 1: Normal completion (no break executed -> else block runs)
search_target = 5
print(f"Case 1: Searching for {search_target} in {numbers}")
for num in numbers:
    if num == search_target:
        print(f"Found {search_target}!")
        break
else:
    print(f"{search_target} was not found. (for-else block executed)")

# Case 2: Early termination via break (else block is skipped)
search_target = 6
print(f"\nCase 2: Searching for {search_target} in {numbers}")
for num in numbers:
    if num == search_target:
        print(f"Found {search_target}! Stopping search with break.")
        break
else:
    print(f"{search_target} was not found. (for-else block executed)")
