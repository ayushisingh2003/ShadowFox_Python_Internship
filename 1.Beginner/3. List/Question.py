# Justice League List Operations

# Step 1: Create the initial list
justice_league = [
    "Superman",
    "Batman",
    "Wonder Woman",
    "Flash",
    "Aquaman",
    "Green Lantern"
]

print("Initial Justice League List:")
print(justice_league)


# Task 1: Calculate the number of members
print("\n1. Number of members in the Justice League:")
print(len(justice_league))


# Task 2: Add Batgirl and Nightwing
justice_league.append("Batgirl")
justice_league.append("Nightwing")

print("\n2. After adding Batgirl and Nightwing:")
print(justice_league)


# Task 3: Move Wonder Woman to the beginning
justice_league.remove("Wonder Woman")
justice_league.insert(0, "Wonder Woman")

print("\n3. Wonder Woman becomes the leader:")
print(justice_league)


# Task 4: Separate Aquaman and Flash
# Move Green Lantern between Aquaman and Flash

justice_league.remove("Green Lantern")

aquaman_index = justice_league.index("Aquaman")
justice_league.insert(aquaman_index , "Green Lantern")

print("\n4. Green Lantern moved between Aquaman and Flash:")
print(justice_league)


# Task 5: Replace the existing team with a new one

justice_league = [
    "Cyborg",
    "Shazam",
    "Hawkgirl",
    "Martian Manhunter",
    "Green Arrow"
]

print("\n5. New Justice League Team:")
print(justice_league)


# Task 6: Sort alphabetically

justice_league.sort()

print("\n6. Justice League after sorting alphabetically:")
print(justice_league)

print("\nNew Leader of the Justice League:")
print(justice_league[0])