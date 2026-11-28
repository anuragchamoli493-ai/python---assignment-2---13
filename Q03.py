# Question 3: Write a program to calculate the remainder without using the modulus operator.

dividend = 29
divisor = 5

# Formula: Remainder = Dividend - (Divisor * Quotient)
quotient = dividend // divisor
remainder = dividend - (divisor * quotient)

print("Dividend:", dividend)
print("Divisor:", divisor)
print("Calculated Remainder without % =", remainder)
