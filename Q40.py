# Question 40: Write a program to print all prime numbers within a given range.

start = int(input("Enter the start of the range: "))
end = int(input("Enter the end of the range: "))

if start > end:
    print("Error: Start of the range must be less than or equal to the end.")
else:
    primes = []
    for num in range(max(2, start), end + 1):
        is_prime = True
        for divisor in range(2, int(num ** 0.5) + 1):
            if num % divisor == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(num)

    if primes:
        print(f"Prime numbers between {start} and {end}: {primes}")
    else:
        print(f"There are no prime numbers between {start} and {end}.")
