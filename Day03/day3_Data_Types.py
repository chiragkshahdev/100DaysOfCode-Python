# Day 3 - Python Data Types - BSc IT

# --- 1. DATA TYPES DEMO ---
print("=== 1. Basic Data Types ===")
name = "Virar Student"
print(f"String: {name} -> {type(name)}")

roll = 101
print(f"Integer: {roll} -> {type(roll)}")

cgpa = 8.8
print(f"Float: {cgpa} -> {type(cgpa)}")

is_present = True
print(f"Boolean: {is_present} -> {type(is_present)}")

# --- 2. TYPE CONVERSION (Most Important for Exam) ---
print("\n=== 2. Type Conversion ===")
num_text = "123"
print(f"Before: {num_text} is {type(num_text)}")
num_int = int(num_text)
print(f"After int(): {num_int} is {type(num_int)}")
print(f"Addition: {num_int + 7}")

# input() always gives String
age_str = input("\nEnter your age: ") # e.g. 18
age = int(age_str)
print(f"Next year you will be {age + 1} years old")

# --- 3. MATHEMATICAL OPERATIONS ---
print("\n=== 3. Maths with Data Types ===")
print(f"6 + 2 = {6 + 2}")
print(f"6 - 2 = {6 - 2}")
print(f"6 * 2 = {6 * 2}")
print(f"6 / 2 = {6 / 2} -> always float")
print(f"6 // 2 = {6 // 2} -> int division")
print(f"6 ** 2 = {6 ** 2} -> power")
print(f"6 % 2 = {6 % 2} -> remainder")

# --- 4. BMI CALCULATOR - Project 1 ---
print("\n=== 4. Project: BMI Calculator ===")
height = float(input("Enter height in m (e.g. 1.75): "))
weight = int(input("Enter weight in kg (e.g. 70): "))
bmi = weight / (height ** 2)
print(f"Your BMI is: {int(bmi)}") # as per Day 3 task

# --- 5. LIFE IN WEEKS - Project 2 ---
print("\n=== 5. Project: Life in Weeks ===")
age = int(input("What is your current age? "))
years_left = 90 - age
days = years_left * 365
weeks = years_left * 52
months = years_left * 12
print(f"You have {days} days, {weeks} weeks, and {months} months left.")

# --- 6. TIP CALCULATOR - Project 3 (Revision) ---
print("\n=== 6. Project: Tip Calculator ===")
bill = float(input("What was the total bill? $"))
tip = int(input("What % tip? 10, 12 or 15? "))
people = int(input("How many people to split? "))
total = bill * (1 + tip / 100)
per_person = round(total / people, 2)
print(f"Each person should pay: ${per_person:.2f}")