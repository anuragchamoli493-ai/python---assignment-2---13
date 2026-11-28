# Question 30: Write a program to calculate electricity charges using different slabs with nested if statements.

units = int(input("Enter electricity units consumed: "))

bill = 0

if units <= 100:
    bill = units * 3.0
else:
    if units <= 200:
        bill = (100 * 3.0) + ((units - 100) * 4.5)
    else:
        bill = (100 * 3.0) + (100 * 4.5) + ((units - 200) * 6.0)

print("Total Electricity Bill: Rs.", bill)
