# Question 45: Write a program to demonstrate the use of the break statement in a loop.

print("Loop runs from 1 to 10, but breaks when reaching 5:")
for i in range(1, 11):
    if i == 5:
        print("Breaking loop at i =", i)
        break
    print("i =", i)

print("Loop ended.")
