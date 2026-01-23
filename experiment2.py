# Question 1: Check whether the given number is divisible by 3 and 5 both.
print("--- Question 1 ---")
num1 = int(input("Enter a number: "))
if num1 % 3 == 0 and num1 % 5 == 0:
    print(f"{num1} is divisible by both 3 and 5")
else:
    print(f"{num1} is not divisible by both 3 and 5")

# Question 2: Check whether a given number is multiple of five or not.
print("\n--- Question 2 ---")
num2 = int(input("Enter a number: "))
if num2 % 5 == 0:
    print(f"{num2} is a multiple of 5")
else:
    print(f"{num2} is not a multiple of 5")

# Question 3: Find the greatest among the two numbers. If numbers are equal than print "numbers are equal".
print("\n--- Question 3 ---")
n3_a = int(input("Enter first number: "))
n3_b = int(input("Enter second number: "))

if n3_a == n3_b:
    print("numbers are equal")
elif n3_a > n3_b:
    print(f"{n3_a} is greater than {n3_b}")
else:
    print(f"{n3_b} is greater than {n3_a}")

# Question 4: Find the greatest among three numbers assuming no two values are same.
print("\n--- Question 4 ---")
n4_a = int(input("Enter first number: "))
n4_b = int(input("Enter second number: "))
n4_c = int(input("Enter third number: "))

if n4_a > n4_b and n4_a > n4_c:
    print(f"{n4_a} is the greatest")
elif n4_b > n4_a and n4_b > n4_c:
    print(f"{n4_b} is the greatest")
else:
    print(f"{n4_c} is the greatest")

# Question 5: Check whether the quadratic equation has real roots or imaginary roots. Display the roots.
print("\n--- Question 5 ---")
import cmath

a = float(input("Enter coefficient a: "))
b = float(input("Enter coefficient b: "))
c = float(input("Enter coefficient c: "))

# Quadratic formula: (-b ± sqrt(b^2 - 4ac)) / 2a
d = (b**2) - (4*a*c)

root1 = (-b - cmath.sqrt(d)) / (2*a)
root2 = (-b + cmath.sqrt(d)) / (2*a)

if d < 0:
    print("The equation has imaginary roots")
elif d == 0:
    print("The equation has real and equal roots")
else:
    print("The equation has real and distinct roots")

print(f"Roots are: {root1} and {root2}")

# Question 6: Find whether a given year is a leap year or not.
print("\n--- Question 6 ---")
year = int(input("Enter year: "))

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} is a leap year")
else:
    print(f"{year} is not a leap year")

# Question 7: Write a program which takes any date as input and display next date of the calendar.
print("\n--- Question 7 ---")
day = int(input("Enter day: "))
month = int(input("Enter month: "))
year_val = int(input("Enter year: ")) # using year_val to avoid conflict with previous 'year' variable if run sequentially

print(f"Input date: {day}-{month}-{year_val}")

# Days in each month
if (year_val % 4 == 0 and year_val % 100 != 0) or (year_val % 400 == 0):
    feb_days = 29
else:
    feb_days = 28

month_days = [0, 31, feb_days, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

if 1 <= month <= 12 and 1 <= day <= month_days[month]:
    day += 1
    if day > month_days[month]:
        day = 1
        month += 1
        if month > 12:
            month = 1
            year_val += 1
    print(f"Next date: {day}-{month}-{year_val}")
else:
    print("Invalid date entered.")


# Question 8: Print the grade sheet of a student for the given range of cgpa.
print("\n--- Question 8 ---")
name = input("Enter Name: ")
roll_number = input("Enter Roll Number: ")
sapid = input("Enter SAPID: ")
sem = input("Enter Semester: ")
course = input("Enter Course: ")

print("Enter marks for the following subjects:")
pds_marks = float(input("PDS: "))
python_marks = float(input("Python: "))
chemistry_marks = float(input("Chemistry: "))
english_marks = float(input("English: "))
physics_marks = float(input("Physics: "))

total_marks = pds_marks + python_marks + chemistry_marks + english_marks + physics_marks
percentage = (total_marks / 500) * 100
cgpa = percentage / 10

grade = "F"
if 0 <= cgpa <= 3.4:
    grade = "F"
elif 3.5 <= cgpa <= 5.0:
    grade = "C+"
elif 5.1 <= cgpa <= 6.0:
    grade = "B"
elif 6.1 <= cgpa <= 7.0:
    grade = "B+"
elif 7.1 <= cgpa <= 8.0:
    grade = "A"
elif 8.1 <= cgpa <= 9.0:
    grade = "A+"
elif 9.1 <= cgpa <= 10.0:
    grade = "O (Outstanding)"

print("\nSample Gradesheet")
print(f"Name: {name}")
print(f"Roll Number: {roll_number} SAPID: {sapid}")
print(f"Sem: {sem} Course: {course}")
print("Subject name: Marks")
print(f"PDS: {pds_marks}")
print(f"Python: {python_marks}")
print(f"Chemistry: {chemistry_marks}")
print(f"English: {english_marks}")
print(f"Physics: {physics_marks}")
print(f"Percentage: {percentage}%")
print(f"CGPA:{cgpa}")
print(f"Grade: {grade}")
