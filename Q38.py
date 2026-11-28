# Question 38: Write a program to calculate the sum of digits of a given number.

num = int(input("Enter an integer: "))

temp = abs(num)
sum_digits = 0

while temp > 0:
    digit = temp % 10
    sum_digits = sum_digits + digit
    temp = temp // 10

print("Sum of digits of", num, "is:", sum_digits)
