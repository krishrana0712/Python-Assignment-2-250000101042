# Assignment 2, Question 27: Write a program to assign grades based on student marks using if-elif-else.

m = float(input("Enter marks: "))
if m >= 90: g = "A+"
elif m >= 80: g = "A"
elif m >= 70: g = "B"
elif m >= 60: g = "C"
elif m >= 50: g = "D"
else: g = "F"
print("Grade:", g)
