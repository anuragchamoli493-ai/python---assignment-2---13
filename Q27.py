# Question 27: Write a program to assign grades based on student marks using if-elif-else.

marks = float(input("Enter student marks (out of 100): "))

print("Student: Anurag Chamoli (Roll No: 13)")
if marks >= 90:
    print("Grade: A+ (Outstanding)")
elif marks >= 80:
    print("Grade: A (Excellent)")
elif marks >= 70:
    print("Grade: B (Good)")
elif marks >= 60:
    print("Grade: C (Average)")
elif marks >= 50:
    print("Grade: D (Pass)")
else:
    print("Grade: F (Fail)")
