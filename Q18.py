# Question 18: Write a program to demonstrate membership operators in and not in.

sample_text = input("Enter a sentence or word: ")
search_term = input("Enter a character or substring to search for: ")

print(f"\nChecking membership in '{sample_text}':")
print(f"'{search_term}' in sample_text     : {search_term in sample_text}")
print(f"'{search_term}' not in sample_text : {search_term not in sample_text}")

fruits = ["apple", "banana", "mango", "orange"]
print(f"\nSample list: {fruits}")
print(f"'banana' in fruits     : {'banana' in fruits}")
print(f"'grape' not in fruits  : {'grape' not in fruits}")
