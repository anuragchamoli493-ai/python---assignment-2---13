# Question 25: Write a program to check whether a given year is a leap year.

year = int(input("Enter a year: "))

# A leap year is divisible by 4, except century years must be divisible by 400
if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print(year, "is a LEAP YEAR.")
else:
    print(year, "is NOT a leap year.")
