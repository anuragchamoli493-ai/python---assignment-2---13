# Question 19: Write a program to demonstrate identity operators is and is not.

list1 = [1, 2, 3]
list2 = [1, 2, 3]
list3 = list1

# '==' checks if values are equal
print("list1 == list2 :", list1 == list2)

# 'is' checks if both point to the exact same memory location
print("list1 is list2 :", list1 is list2)
print("list1 is list3 :", list1 is list3)
print("list1 is not list2 :", list1 is not list2)
