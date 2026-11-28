# Question 28: Write a program to check whether a character is a vowel or consonant.

char = input("Enter a single alphabet character: ").lower()

if char in ['a', 'e', 'i', 'o', 'u']:
    print(char, "is a VOWEL.")
elif char.isalpha():
    print(char, "is a CONSONANT.")
else:
    print("Invalid input! Please enter an alphabet.")
