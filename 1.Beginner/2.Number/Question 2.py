'''2. In a village, there is a circular pond with a radius of 84 meters. Calculate the
area of the pond using the formula: Circle Area = π r^2. (Use the value 3.14 for π)
Bonus Question: If there is exactly 1.4 liters of water in a square meter, what is the
total amount of water in the pond? Print the answer without any decimal point in
it. Hint: Circle Area = π r^2 Water in the pond = Pond Area Water per Square
Meter'''

'''Program to calculate the area of a circular pond and the total amount of water in the pond.
'''
# Step 1: Store the given values
radius = 84           # Radius of the pond in meters
pi = 3.14             # Value of π
water_per_sq_meter = 1.4   # Water in liters per square meter

# Step 2: Calculate the area of the pond
# Formula: Area = π × r × r
area = pi * radius * radius

# Step 3: Calculate the total amount of water
# Formula: Water = Area × Water per Square Meter
total_water = area * water_per_sq_meter

# Step 4: Display the results
print("Radius of Pond:", radius, "meters")
print("Area of Pond:", area, "square meters")