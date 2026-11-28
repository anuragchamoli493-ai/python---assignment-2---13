# Question 36: Write a program to reverse a given integer using a while loop.

num = int(input("Enter an integer: "))

original = num
reversed_num = 0

while num > 0:
    digit = num % 10
    reversed_num = (reversed_num * 10) + digit
    num = num // 10

print("Original number:", original)
print("Reversed number:", reversed_num)
