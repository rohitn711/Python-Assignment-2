# Question 26: Write a program to check whether a person is eligible to vote.

age = int(input("Enter your age: "))

if age < 0:
    print("Error: Age cannot be negative.")
elif age >= 18:
    print(f"Age {age}: You are eligible to vote.")
else:
    print(f"Age {age}: You are not eligible to vote. You can vote in {18 - age} year(s).")
