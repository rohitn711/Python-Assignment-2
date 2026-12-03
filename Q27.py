# Question 27: Write a program to assign grades based on student marks using if-elif-else.

marks = float(input("Enter student marks (0 to 100): "))

if marks < 0 or marks > 100:
    print("Error: Marks must be between 0 and 100.")
elif marks >= 90:
    print("Grade: A+")
elif marks >= 80:
    print("Grade: A")
elif marks >= 70:
    print("Grade: B")
elif marks >= 60:
    print("Grade: C")
elif marks >= 50:
    print("Grade: D")
elif marks >= 40:
    print("Grade: E")
else:
    print("Grade: F (Fail)")
