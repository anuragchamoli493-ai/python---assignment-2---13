# Question 34: Write a program to calculate the factorial of a given number using a loop.

num = int(input("Enter a positive number: "))

fact = 1
for i in range(1, num + 1):
    fact = fact * i

print("Factorial of", num, "is:", fact)
