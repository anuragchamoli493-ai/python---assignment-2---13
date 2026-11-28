# Question 47: Write a program to demonstrate the use of the pass statement inside a loop.

print("Demonstrating pass statement:")
for i in range(1, 6):
    if i == 3:
        # pass is a null statement used as a placeholder
        pass
        print("pass executed at i = 3")
    else:
        print("i =", i)
