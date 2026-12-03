# Question 19: Write a program to demonstrate identity operators is and is not.

list_one = [10, 20, 30]
list_two = [10, 20, 30]
list_three = list_one

print(f"list_one = {list_one} (id: {id(list_one)})")
print(f"list_two = {list_two} (id: {id(list_two)})")
print(f"list_three = list_one (id: {id(list_three)})\n")

print(f"list_one == list_two    : {list_one == list_two}  (same values)")
print(f"list_one is list_two    : {list_one is list_two} (different objects in memory)")
print(f"list_one is not list_two: {list_one is not list_two}")
print(f"list_one is list_three  : {list_one is list_three}  (same object reference)")

placeholder = None
print(f"\nplaceholder is None     : {placeholder is None}")
print(f"list_one is not None    : {list_one is not None}")
