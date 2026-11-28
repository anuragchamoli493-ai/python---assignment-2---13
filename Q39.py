# Question 39: Write a program to check whether a number is prime using a loop.

num = int(input("Enter a number: "))

is_prime = True

if num <= 1:
    is_prime = False
else:
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break

if is_prime:
    print(num, "is a PRIME number.")
else:
    print(num, "is NOT a prime number.")
