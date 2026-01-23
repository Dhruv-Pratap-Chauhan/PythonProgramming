# Experiment 1 - Combined Questions

# ---------------------------------------------------------
# Question 2: Create a variable to store your age and print its type using type().
# ---------------------------------------------------------
age = 20
print("Question 2 Output:")
print(type(age))
print("-" * 30)

# ---------------------------------------------------------
# Question 3: Declare a string variable called x and assign it the value "Hello". Print out the value of x.
# ---------------------------------------------------------
x = "Hello"
print("Question 3 Output:")
print(x)
print("-" * 30)

# ---------------------------------------------------------
# Question 4: Take different data types and print values using print function.
# ---------------------------------------------------------
val1 = 10
val2 = 20.5
val3 = "Python"
val4 = True
print("Question 4 Output:")
print(val1)
print(val2)
print(val3)
print(val4)
print("-" * 30)

# ---------------------------------------------------------
# Question 5: Declare x, y and z as integers. Assign 9 to x, 7 to y, perform +, *, /, - and print results.
# ---------------------------------------------------------
x = 9
y = 7
z = 0
print("Question 5 Output:")
print(f"Addition: {x + y}")
print(f"Multiplication: {x * y}")
print(f"Division: {x / y}")
print(f"Subtraction: {x - y}")
print("-" * 30)

# ---------------------------------------------------------
# Question 6: Write a program to compute the length of the hypotenuse (c) using Pythagoras theorem.
# ---------------------------------------------------------
a = 3
b = 4
c = (a**2 + b**2)**0.5
print("Question 6 Output:")
print(f"Hypotenuse: {c}")
print("-" * 30)

# ---------------------------------------------------------
# Question 7: Write a program to find simple interest.
# ---------------------------------------------------------
p = 1000
r = 5
t = 2
si = (p * r * t) / 100
print("Question 7 Output:")
print(f"Simple Interest: {si}")
print("-" * 30)

# ---------------------------------------------------------
# Question 8: Write a program to find area of triangle when length of sides are given.
# ---------------------------------------------------------
a = 5
b = 6
c = 7
s = (a + b + c) / 2
area = (s * (s - a) * (s - b) * (s - c)) ** 0.5
print("Question 8 Output:")
print(f"Area of triangle: {area}")
print("-" * 30)

# ---------------------------------------------------------
# Question 9: Write a program to convert given seconds into hours, minutes and remaining seconds.
# ---------------------------------------------------------
total_seconds = 4000
hours = total_seconds // 3600
remaining = total_seconds % 3600
minutes = remaining // 60
seconds = remaining % 60
print("Question 9 Output:")
print(f"Hours: {hours}, Minutes: {minutes}, Seconds: {seconds}")
print("-" * 30)

# ---------------------------------------------------------
# Question 10: Write a program to swap two numbers without taking additional variable.
# ---------------------------------------------------------
a = 10
b = 20
print("Question 10 Output:")
print(f"Before Swap: a={a}, b={b}")
a = a + b
b = a - b
a = a - b
print(f"After Swap: a={a}, b={b}")
print("-" * 30)

# ---------------------------------------------------------
# Question 11: Write a program to find sum of first n natural numbers.
# ---------------------------------------------------------
n = 10
sum_val = n * (n + 1) // 2
print("Question 11 Output:")
print(f"Sum of first {n} natural numbers: {sum_val}")
print("-" * 30)

# ---------------------------------------------------------
# Question 12: Write a program to print truth table for bitwise operators (&, | and ^ operators).
# ---------------------------------------------------------
print("Question 12 Output (Truth Table: &, |, ^):")
for a_val, b_val in [(0, 0), (0, 1), (1, 0), (1, 1)]:
    print(f"a={a_val}, b={b_val} -> AND: {a_val & b_val}, OR: {a_val | b_val}, XOR: {a_val ^ b_val}")
print("-" * 30)

# ---------------------------------------------------------
# Question 13: Write a program to find left shift and right shift values of a given number.
# ---------------------------------------------------------
num = 10
print("Question 13 Output:")
print(f"Original: {num}")
print(f"Left shift (num << 1): {num << 1}")
print(f"Right shift (num >> 1): {num >> 1}")
print("-" * 30)

# ---------------------------------------------------------
# Question 14: Using membership operator find whether a given number is in sequence (10,20,56,78,89).
# ---------------------------------------------------------
seq = (10, 20, 56, 78, 89)
num = 56
print("Question 14 Output:")
print(f"Does {num} exist in {seq}? {num in seq}")
print("-" * 30)
