# Question 28: Write a program to check whether a character is a vowel or consonant.

char = input("Enter a single alphabet character: ").strip()

if len(char) != 1 or not char.isalpha():
    print("Error: Please enter a single valid alphabet letter (A-Z or a-z).")
elif char.lower() in ("a", "e", "i", "o", "u"):
    print(f"'{char}' is a vowel.")
else:
    print(f"'{char}' is a consonant.")
