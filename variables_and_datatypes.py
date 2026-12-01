
# ==================================================
# PYTHON LEARNING JOURNEY
# VARIABLES AND DATA TYPES
# ==================================================


# 1. VARIABLES

name = "Suji"
age = 20
cgpa = 8.85

print("Name:", name)
print("Age:", age)
print("CGPA:", cgpa)


# 2. VARIABLE REASSIGNMENT

age = 21
print("Updated age:", age)


# 3. MULTIPLE VARIABLE ASSIGNMENT

a, b, c = 10, 20, 30

print(a, b, c)

x = y = z = 100

print(x, y, z)


# 4. SWAPPING VARIABLES

first = 10
second = 20

first, second = second, first

print("First:", first)
print("Second:", second)


# 5. BASIC DATA TYPES

integer_value = 100
float_value = 25.5
string_value = "Python"
boolean_value = True

print(integer_value)
print(float_value)
print(string_value)
print(boolean_value)


# 6. CHECKING DATA TYPES

print(type(integer_value))
print(type(float_value))
print(type(string_value))
print(type(boolean_value))


# 7. IMPLICIT TYPE CONVERSION

num1 = 10
num2 = 5.5

result = num1 + num2

print("Result:", result)
print("Result type:", type(result))


# 8. EXPLICIT TYPE CONVERSION

a = "100"

converted_value = int(a)

print(converted_value)
print(type(converted_value))

print(float(10))
print(int(25.9))
print(str(500))


# 9. USER INPUT

user_name = input("Enter your name: ")

print("Welcome", user_name)


# 10. INTEGER INPUT

user_age = int(input("Enter your age: "))

print("Your age is:", user_age)
print(type(user_age))


# 11. FLOAT INPUT

user_cgpa = float(input("Enter your CGPA: "))

print("Your CGPA is:", user_cgpa)


# 12. PRACTICE - ADDITION

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print("Sum:", num1 + num2)


# 13. PRACTICE - AREA OF RECTANGLE

length = float(input("Enter length: "))
breadth = float(input("Enter breadth: "))

area = length * breadth

print("Area of rectangle:", area)


# 14. PRACTICE - TYPE CONVERSION

number = float(input("Enter a decimal number: "))

converted_number = int(number)

print("Original value:", number)
print("Converted value:", converted_number)
