# Question 6: Write a program to demonstrate the difference between / and // operators.

a = 15
b = 4

# / gives exact floating-point division
res1 = a / b

# // gives integer floor division
res2 = a // b

print("a =", a, ", b =", b)
print("15 / 4  (True division)  =", res1, "Type:", type(res1))
print("15 // 4 (Floor division) =", res2, "Type:", type(res2))
