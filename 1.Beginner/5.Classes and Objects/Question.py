# Create Avenger class
class Avenger:
    def __init__(self, name, age, gender, super_power, weapon, leader):
        self.name = name
        self.age = age
        self.gender = gender
        self.super_power = super_power
        self.weapon = weapon
        self.leader = leader

    # Method to display information
    def get_info(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Gender:", self.gender)
        print("Super Power:", self.super_power)
        print("Weapon:", self.weapon)
        print()

    # Method to check leader
    def is_leader(self):
        if self.leader:
            print(self.name, "is the Leader.")
        else:
            print(self.name, "is not the Leader.")
        print()


# List of superheroes
super_heroes = [
    "Captain America",
    "Iron Man",
    "Black Widow",
    "Hulk",
    "Thor",
    "Hawkeye"
]

# Create objects
captain = Avenger("Captain America", 100, "Male", "Super Strength", "Shield", True)
ironman = Avenger("Iron Man", 48, "Male", "Technology", "Armor", False)
blackwidow = Avenger("Black Widow", 35, "Female", "Superhuman", "Batons", False)
hulk = Avenger("Hulk", 49, "Male", "Unlimited Strength", "No Weapon", False)
thor = Avenger("Thor", 1500, "Male", "Super Energy", "Mjölnir", False)
hawkeye = Avenger("Hawkeye", 40, "Male", "Fighting Skills", "Bow and Arrows", False)

# Store all objects in a list
avengers = [captain, ironman, blackwidow, hulk, thor, hawkeye]

# Display information of all Avengers
for hero in avengers:
    hero.get_info()
    hero.is_leader()