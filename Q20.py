# Question 20: Write a program to evaluate expressions and demonstrate Python operator precedence.

# Operator precedence: () > ** > * / > + - > comparisons > logical
expression_result = 5 + 2 * 3 ** 2

print("Expression: 5 + 2 * 3 ** 2")
print("1. 3 ** 2 is evaluated first (= 9)")
print("2. 2 * 9 is evaluated second (= 18)")
print("3. 5 + 18 is evaluated last (= 23)")
print("Result =", expression_result)
