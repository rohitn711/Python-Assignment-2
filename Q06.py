# Question 6: Write a program to demonstrate the difference between / and // operators.

numerator = float(input("Enter the numerator: "))
denominator = float(input("Enter the denominator (non-zero): "))

if denominator == 0:
    print("Error: Division by zero is not allowed.")
else:
    true_division = numerator / denominator
    floor_division = numerator // denominator

    print(f"True division ({numerator} / {denominator}) = {true_division}")
    print(f"Floor division ({numerator} // {denominator}) = {floor_division}")
    print("Note: '/' returns the exact floating-point quotient, whereas '//' rounds down to the nearest floor value.")
