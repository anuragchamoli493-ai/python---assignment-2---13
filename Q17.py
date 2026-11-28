# Question 17: Write a program to check whether a number is even or odd using a bitwise operator.

num = 13

# In binary, odd numbers have their last bit as 1
if num & 1 == 1:
    print(num, "is an ODD number.")
else:
    print(num, "is an EVEN number.")
