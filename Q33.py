# Question 33: Write a program to calculate the sum of the first N natural numbers.

n = int(input("Enter value of N: "))

total = 0
for i in range(1, n + 1):
    total = total + i

print("Sum of first", n, "natural numbers =", total)
