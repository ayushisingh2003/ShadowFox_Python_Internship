import random

# List of words and hints
words = {
    "python": "A popular programming language",
    "computer": "An electronic machine",
    "elephant": "The largest land animal",
    "keyboard": "Used to type on a computer",
    "internet": "Global network connecting computers",
    "mountain": "A very high natural elevation",
    "python": "A popular programming language",
    "computer": "An electronic machine",
    "keyboard": "Used to type on a computer",
    "monitor": "Displays output from a computer",
    "internet": "Global network connecting computers",
    "browser": "Used to access websites",
    "database": "Stores organized information",
    "algorithm": "A step-by-step solution to a problem",
    "software": "Programs that run on a computer",
    "hardware": "Physical parts of a computer",
    "compiler": "Converts source code into machine code",
    "variable": "Stores a value in programming",
    "function": "A reusable block of code",
    "operator": "Performs mathematical or logical operations",
    "developer": "A person who writes computer programs",
    "network": "Connected computers that share resources",
    "firewall": "Protects a network from unauthorized access",
    "encryption": "Converts data into a secret code",
    "cybersecurity": "Protecting computers and networks from attacks",
    "phishing": "A cyberattack that tricks users into revealing information",
    "password": "A secret code used to access an account",
    "android": "Google's mobile operating system",
    "laptop": "A portable personal computer",
    "elephant": "The largest land animal",
    "giraffe": "The tallest land animal",
    "kangaroo": "An Australian animal that hops",
    "dolphin": "An intelligent marine mammal",
    "penguin": "A bird that cannot fly but can swim",
    "tiger": "A large striped wild cat",
    "mountain": "A very high natural elevation",
    "desert": "A dry area with very little rainfall",
    "volcano": "A mountain that erupts lava",
    "ocean": "The largest body of salt water",
    "rainbow": "Appears in the sky after rain",
    "library": "A place where books are kept",
    "hospital": "A place where patients receive treatment",
    "teacher": "A person who educates students",
    "student": "A person who studies in school or college",
    "engineer": "A professional who designs and builds things",
    "airplane": "A vehicle that flies in the sky",
    "bicycle": "A two-wheeled vehicle powered by pedaling",
    "football": "A popular team sport played with a ball",
    "cricket": "A bat-and-ball sport popular in India",
    "chocolate": "A sweet food made from cocoa",
    "pizza": "A popular Italian dish with cheese and toppings",
    "sandwich": "Food made by placing filling between slices of bread",
    "calendar": "Shows days, months, and years",
    "umbrella": "Used for protection from rain",
    "television": "An electronic device used to watch programs",
    "camera": "Used to capture photos and videos",
    "telephone": "Used to make voice calls",
    "calculator": "Used to perform mathematical calculations",
    "apple": "A popular fruit",
    "banana": "A long yellow fruit",
    "mango": "The national fruit of India",
    "orange": "A citrus fruit",
    "grapes": "Small fruits that grow in bunches",
    "watermelon": "A large green fruit with red flesh",
    "pineapple": "A tropical fruit with a spiky skin",
    "strawberry": "A small red fruit with seeds outside",
    "papaya": "A tropical fruit with orange flesh",
    "coconut": "A hard-shelled tropical fruit",

    "lion": "Known as the king of the jungle",
    "tiger": "A striped wild cat",
    "elephant": "The largest land animal",
    "giraffe": "The tallest land animal",
    "zebra": "An animal with black and white stripes",
    "monkey": "Loves bananas and climbs trees",
    "rabbit": "Has long ears and hops",
    "camel": "Known as the ship of the desert",
    "kangaroo": "An Australian hopping animal",
    "penguin": "A bird that cannot fly",

    "computer": "An electronic machine",
    "keyboard": "Used for typing",
    "monitor": "Displays images and videos",
    "mouse": "Used to control the cursor",
    "printer": "Produces hard copies",
    "scanner": "Converts paper documents into digital form",
    "speaker": "Produces sound",
    "microphone": "Records voice",
    "internet": "A global network",
    "website": "A collection of web pages",
    "browser": "Used to open websites",
    "software": "Programs running on a computer",
    "hardware": "Physical parts of a computer",
    "database": "Stores organized data",
    "algorithm": "Step-by-step problem-solving process",
    "function": "Reusable block of code",
    "variable": "Stores a value",
    "compiler": "Converts code into machine language",
    "python": "A programming language",
    "javascript": "Programming language for web development",

    "school": "A place to study",
    "college": "Higher education institution",
    "teacher": "Educates students",
    "student": "A person who learns",
    "library": "Place where books are kept",
    "classroom": "Where students attend lessons",
    "notebook": "Used for writing notes",
    "pencil": "Used for writing",
    "eraser": "Removes pencil marks",
    "calculator": "Performs mathematical calculations",

    "hospital": "Treats sick people",
    "doctor": "Treats patients",
    "nurse": "Assists doctors",
    "medicine": "Used to treat diseases",
    "ambulance": "Emergency medical vehicle",
    "pharmacy": "Sells medicines",

    "football": "Popular team sport",
    "cricket": "Very popular in India",
    "basketball": "Played with a hoop",
    "volleyball": "Played over a net",
    "badminton": "Played with a shuttlecock",
    "tennis": "Played with a racket",
    "hockey": "Played with sticks",
    "chess": "A board game of strategy",

    "pizza": "Italian food with cheese",
    "burger": "Fast food with a bun",
    "sandwich": "Bread with filling",
    "chocolate": "Sweet made from cocoa",
    "icecream": "Frozen dessert",
    "biscuit": "Crunchy baked snack",
    "noodles": "Long thin pasta",
    "coffee": "Popular hot drink",
    "tea": "India's favorite beverage",

    "india": "Country famous for the Taj Mahal",
    "japan": "Country famous for sushi",
    "canada": "Country with maple leaf flag",
    "australia": "Country famous for kangaroos",
    "france": "Country famous for the Eiffel Tower",
    "brazil": "Country famous for football",

    "mountain": "Very high natural landform",
    "river": "Natural flowing water",
    "ocean": "Largest body of salt water",
    "desert": "Very dry region",
    "forest": "Area full of trees",
    "volcano": "Mountain that erupts lava",
    "island": "Land surrounded by water",
    "rainbow": "Appears after rain",
    "thunder": "Loud sound during storms",
    "lightning": "Bright flash in the sky",

    "engineer": "Designs and builds things",
    "scientist": "Conducts research",
    "police": "Maintains law and order",
    "lawyer": "Practices law",
    "pilot": "Flies an aircraft",
    "chef": "Cooks food professionally",
    "farmer": "Grows crops",
    "artist": "Creates paintings or drawings",

    "mobile": "Portable communication device",
    "camera": "Captures photos",
    "television": "Used to watch shows",
    "refrigerator": "Keeps food cold",
    "washingmachine": "Cleans clothes",
    "airconditioner": "Cools a room",
    "fan": "Provides airflow",
    "clock": "Shows time",

    "password": "Secret code for login",
    "firewall": "Protects a network",
    "encryption": "Secures data",
    "hacker": "Person skilled in computer security",
    "phishing": "Fraudulent attempt to steal information",
    "malware": "Software designed to harm computers",
    "antivirus": "Protects against malware",
    "cybersecurity": "Protecting digital systems",

    "friendship": "A close relationship",
    "happiness": "Feeling of joy",
    "knowledge": "Information gained through learning",
    "education": "Process of acquiring knowledge",
    "adventure": "An exciting experience",
    "vacation": "Time spent away from work",
    "festival": "A special celebration",
    "birthday": "Annual celebration of birth",
    "holiday": "A day of rest or celebration",
    "success": "Achievement of a goal",
     "airport": "A place where airplanes take off and land",
    "backpack": "A bag carried on your back",
    "balloon": "Filled with air or gas for decoration",
    "battery": "Stores electrical energy",
    "blanket": "Used to keep warm while sleeping",
    "calendar": "Shows days, weeks, and months",
    "captain": "Leader of a team or ship",
    "carpenter": "Builds things from wood",
    "champion": "Winner of a competition",
    "chemical": "A substance used in science",
    "children": "Young boys and girls",
    "chocolate": "Sweet food made from cocoa",
    "classroom": "Room where students learn",
    "clothing": "Things people wear",
    "computer": "Electronic machine for processing data",
    "confident": "Feeling sure about yourself",
    "crocodile": "Large reptile with powerful jaws",
    "currency": "Money used in a country",
    "daughter": "A female child",
    "database": "Collection of organized information",
    "decision": "A choice made after thinking",
    "delivery": "Bringing goods to someone",
    "dinosaur": "Ancient reptile that lived millions of years ago",
    "document": "A written or digital file",
    "elephant": "The largest land animal",
    "engineer": "Designs and builds machines or structures",
    "exercise": "Physical activity for fitness",
    "festival": "Special celebration or event",
    "fireworks": "Colorful explosions in the sky",
    "football": "Popular sport played with a ball",
    "furniture": "Tables, chairs, and other household items",
    "gardener": "Person who grows plants",
    "geography": "Study of Earth's surface",
    "hospital": "Place where patients receive treatment",
    "internet": "Worldwide network of computers",
    "jacket": "Worn to keep warm",
    "journey": "Travel from one place to another",
    "keyboard": "Used to type on a computer",
    "language": "Method of communication",
    "librarian": "Works in a library",
    "lighthouse": "Guides ships at sea",
    "magazine": "Printed publication with articles",
    "manager": "Person who supervises others",
    "medicine": "Used to treat illness",
    "microscope": "Used to see tiny objects",
    "mountain": "Very high natural landform",
    "necklace": "Jewelry worn around the neck",
    "newspaper": "Contains daily news",
    "notebook": "Used for writing notes",
    "painting": "Artwork created with colors",
    "passport": "Needed for international travel",
    "password": "Secret code for login",
    "penguin": "Bird that cannot fly",
    "photograph": "A captured image",
    "pineapple": "Tropical fruit with a rough skin",
    "playground": "Area where children play",
    "pollution": "Contamination of the environment",
    "principal": "Head of a school",
    "question": "Something you ask to get information",
    "railway": "Track used by trains",
    "rainbow": "Appears after rain and sunshine",
    "refrigerator": "Keeps food cold",
    "restaurant": "Place where meals are served",
    "sandwich": "Food between slices of bread",
    "scientist": "Studies science",
    "shoulder": "Body part between neck and arm",
    "software": "Programs used by a computer",
    "spaceship": "Vehicle for space travel",
    "stadium": "Large sports arena",
    "strawberry": "Small red fruit with seeds outside",
    "sunflower": "Tall yellow flowering plant",
    "telephone": "Used to make voice calls",
    "television": "Device used to watch programs",
    "thermometer": "Measures temperature",
    "thunderstorm": "Storm with thunder and lightning",
    "tournament": "Series of competitive games",
    "transport": "Move people or goods",
    "umbrella": "Protects from rain",
    "universe": "Everything that exists in space",
    "vacation": "Holiday from work or school",
    "vegetable": "Edible plant",
    "volleyball": "Sport played over a net",
    "waterfall": "Water falling from a height",
    "watermelon": "Large green fruit with red flesh",
    "weather": "Condition of the atmosphere",
    "wildlife": "Animals living in nature",
    "windmill": "Uses wind to generate power",
    "workshop": "Place where things are made or repaired",
    "airplane": "Aircraft used for travel",
    "adventure": "An exciting experience",
    "birthday": "Annual celebration of birth",
    "butterfly": "Colorful flying insect",
    "education": "Process of learning",
    "friendship": "Close relationship between friends",
    "government": "Rules and manages a country",
    "knowledge": "Information gained through learning",
    "leadership": "Ability to guide others",
    "motivation": "Reason to achieve something",
    "navigation": "Finding the correct route",
    "planet": "Large object orbiting a star",
    "security": "Protection from danger",
    "technology": "Application of scientific knowledge",
    "university": "Institution for higher education"
}


# Hangman stages
hangman = [
    """
     -----
     |   |
         |
         |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
         |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
     |   |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|   |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
    /    |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    =========
    """
]

# Select random word
word = random.choice(list(words.keys()))
hint = words[word]

guessed_letters = []
wrong_guesses = 0
max_wrong = len(hangman) - 1

print("===== HANGMAN GAME =====")
print("Hint:", hint)

while True:
    # Display hangman
    print(hangman[wrong_guesses])

    # Display guessed word
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("Word:", display)

    # Check win
    if "_" not in display:
        print("\n🎉 Congratulations! You guessed the word:", word)
        break

    # Get input
    guess = input("Guess a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet.\n")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.\n")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct!\n")
    else:
        wrong_guesses += 1
        print("Wrong guess!\n")

    # Check lose
    if wrong_guesses == max_wrong:
        print(hangman[wrong_guesses])
        print("💀 Game Over!")
        print("The word was:", word)
        break