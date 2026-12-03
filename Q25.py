# Question 25: Write a program to check whether a given year is a leap year.

year = int(input("Enter a year (positive integer): "))

if year <= 0:
    print("Error: Please enter a valid positive year.")
elif (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} is a leap year.")
else:
    print(f"{year} is NOT a leap year.")
