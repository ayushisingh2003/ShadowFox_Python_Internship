# Program to calculate BMI and determine the BMI category

# Step 1: Take input from the user
height = float(input("Enter height in meters: "))
weight = float(input("Enter weight in kilograms: "))

# Step 2: Calculate BMI
# Formula: BMI = Weight / (Height * Height)
bmi = weight / (height ** 2)

# Step 3: Display the BMI
print("BMI =", round(bmi, 2))

# Step 4: Determine the BMI category
if bmi >= 30:
    print("Category: Obesity")
elif bmi >= 25:
    print("Category: Overweight")
elif bmi >= 18.5:
    print("Category: Normal")
else:
    print("Category: Underweight")