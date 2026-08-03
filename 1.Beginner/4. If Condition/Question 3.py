# Lists of cities
Australia = ["Sydney", "Melbourne", "Brisbane", "Perth"]
UAE = ["Dubai", "Abu Dhabi", "Sharjah", "Ajman"]
India = ["Mumbai", "Bangalore", "Chennai", "Delhi"]

# User input
city1 = input("Enter the first city: ")
city2 = input("Enter the second city: ")

# Function to find country
def find_country(city):
    if city in Australia:
        return "Australia"
    elif city in UAE:
        return "UAE"
    elif city in India:
        return "India"
    else:
        return None

country1 = find_country(city1)
country2 = find_country(city2)

# Check if both cities belong to the same country
if country1 and country2:
    if country1 == country2:
        print("Both cities are in", country1)
    else:
        print("They don't belong to the same country")
else:
    print("One or both city names are invalid")
