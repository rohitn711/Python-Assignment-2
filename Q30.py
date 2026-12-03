# Question 30: Write a program to calculate electricity charges using different slabs with nested if statements.

units = float(input("Enter electricity units consumed: "))

# Slabs:
# 0 - 100 units    : Rs. 1.50 per unit
# 101 - 200 units  : Rs. 2.50 per unit
# 201 - 300 units  : Rs. 4.00 per unit
# Above 300 units  : Rs. 6.00 per unit

if units >= 0:
    if units <= 100:
        total_bill = units * 1.50
    else:
        if units <= 200:
            total_bill = (100 * 1.50) + (units - 100) * 2.50
        else:
            if units <= 300:
                total_bill = (100 * 1.50) + (100 * 2.50) + (units - 200) * 4.00
            else:
                total_bill = (100 * 1.50) + (100 * 2.50) + (100 * 4.00) + (units - 300) * 6.00
    print(f"Total electricity bill for {units} units is Rs. {total_bill:.2f}")
else:
    print("Error: Units consumed cannot be negative.")
