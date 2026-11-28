# Question 35: Write a program to print the multiplication table of a given number.

num = int(input("Enter a number for multiplication table: "))

print("Multiplication Table for", num, ":")
for i in range(1, 11):
    print(num, "x", i, "=", num * i)
