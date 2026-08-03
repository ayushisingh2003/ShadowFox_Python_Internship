''' If you cross a 490meterlong street in 7 minutes, calculate your speed in meters
per second. Print the answer without any decimal point in it. Hint: Speed =
Distance / Time'''

# Program to calculate speed in meters per second

# Step 1: Store the given values
distance = 490      # Distance in meters
time_minutes = 7    # Time in minutes

# Step 2: Convert minutes into seconds
time_seconds = time_minutes * 60

# Step 3: Calculate speed
# Formula: Speed = Distance / Time
speed = distance / time_seconds

# Step 4: Print the results
print("Distance:", distance, "meters")
print("Time:", time_minutes, "minutes")
print("Time in Seconds:", time_seconds, "seconds")

# Print speed without decimal point
print("Speed:", int(speed), "meters/second")