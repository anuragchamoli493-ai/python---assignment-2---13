# Question 48: Write a program to demonstrate the else clause of a for loop.

print("Case 1: Loop finishes normally")
for i in range(1, 4):
    print("Item:", i)
else:
    print("for loop completed without encountering break.")

print("\nCase 2: Loop exits using break")
for i in range(1, 4):
    if i == 2:
        print("Breaking at 2")
        break
else:
    print("This else block will not run.")
