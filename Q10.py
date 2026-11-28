# Question 10: Write a program to calculate the sum of the digits of a two-digit number.

num = 58

# Tens digit is obtained by dividing by 10
tens = num // 10
# Units digit is obtained by modulus 10
units = num % 10

sum_of_digits = tens + units

print("Number:", num)
print("Tens digit:", tens)
print("Units digit:", units)
print("Sum of digits =", sum_of_digits)
