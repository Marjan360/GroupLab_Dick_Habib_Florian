"""
Group: 4
Name: Esther Dick, Maeve Florian, Marjan Habib
Date: 11/23/2026
Course: CSC-157
Lab: Group 
Program Description: A personalized coffee and tea recommendation program for the terminal.
The user answers questions about their beverage preferences, and the program recommends
coffee or tea selections based on their answers.
"""

#============================================================================================================================================
#ESTHER: Classes & Data
#============================================================================================================================================

import random
from beverage_menu import beverage_menu

class Beverage:

    # When a beverage is created, store its details.
    def __init__(
            self, name, beverage_type, flavor, sweetness, 
            bitterness, caffeine, temperature
    ):
        self.__name = name
        self.__type = beverage_type
        self.__flavor = flavor
        self.__sweetness = sweetness
        self.__bitterness = bitterness
        self.__caffeine = caffeine
        self.__temperature = temperature

    # When a beverage is printed, return its details as formatted text.
    def __str__(self):
        beverage_details = (
            f"Beverage name: {self.__name}\n"
            f"Beverage type: {self.__type}\n"
            f"Flavor profile: {self.__flavor}\n"
            f"Sweetness level: {self.__sweetness}\n"
            f"Bitterness level: {self.__bitterness}\n"
            f"Caffeine level: {self.__caffeine}\n"
            f"Serving temperature: {self.__temperature}"
        )
        return beverage_details

    def get_name(self):  # Accessor: reads without changing the name.
        return self.__name

    def get_type(self):  # Accessor: reads without changing the type.
        return self.__type

    # Compare the user's choices in the preferences dictionary with this drink's details.
    # Return a list of the preference names that match, such as "flavor" or "temperature".
    def matching_preferences(self, preferences):
        matches = []

        for preference, beverage_detail in [
            ("flavor", self.__flavor),
            ("sweetness", self.__sweetness),
            ("bitterness", self.__bitterness),
            ("caffeine", self.__caffeine),
            ("temperature", self.__temperature)
        ]:

            if beverage_detail == preferences[preference]:
                matches.append(preference)

        return matches

# Build a list of Beverage objects from the menu entries.
beverages = []
for entry in beverage_menu:
    beverage = Beverage(
        entry["name"],
        entry["beverage_type"],
        entry["flavor"],
        entry["sweetness"],
        entry["bitterness"],
        entry["caffeine"],
        entry["temperature"],
    )
    beverages.append(beverage)




#============================================================================================================================================
#MARJAN: Recommendation Logic System (Decisions & Loops)
#============================================================================================================================================

LEVELS = ["low", "moderate", "high"]

VALID_CHOICES = {
    "type": ["coffee", "tea"],
    "temperature":["hot", "iced"],
    "caffeine": LEVELS,
    "sweetness": LEVELS,
    "bitterness": LEVELS,
    "flavor":["vanilla","chocolate", "caramel", "fruity", "spiced", "roasted", "creamy", "malty", "nutty", "citrus", "floral", "grassy", "mint", "tart"],
}


def get_valid_input(prompt, valid_options): #this'll be used to keep asking the user until they provide us with a valid option 
    while True:
        answer = input(prompt).strip().lower()
        if answer in valid_options:
            return answer
        print("INVALID CHOICE! Please enter one of: " + ", ".join(valid_options))


def get_valid_yes_no(prompt): #this'll be used to ask a yes/no question until the user provides a valid answer (Return True/Flase)
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please Enter 'y' or 'n'")


def score_beverages(beverage_list, answers): #this'll score every beverage of the type the user chooses
    scored = []
    for beverage in beverage_list:
        if beverage.get_type() == answers["type"]:
            matches = beverage.matching_preferences(answers)
            scored.append((beverage, matches, len(matches)))
    return scored   #this returns a list of (beverage, matches, score) tuples; we'll skip drink of other types entirely 


def rank_beverages(scored):  #this'll sort best score first; the ties are broken alphabetically
    return sorted(scored, key=lambda item: (-item[2], item[0].get_name()))


def get_top_matches(beverage_list, answers):  #this'll return every beverage tied for the highest score (may be none, may be 2, so on and so forth)
    ranked = rank_beverages(score_beverages(beverage_list, answers))
    if not ranked:
        return[]

    best_score = ranked[0][2]
    top = []
    for item in ranked:
        if item[2] == best_score:
            top.append(item)
    return top




def get_more_matches(beverage_list, answers, how_many=3): #this is an EXPLORE MORE option where the next-best drinks that still match at least one preference are displayed
    ranked = rank_beverages(score_beverages(beverage_list, answers))
    if not ranked:
        return[]

    best_score = ranked[0][2]
    others = []
    for item in ranked:
        if 0 < item[2] < best_score:
            others.append(item)
    return others[:how_many]







def build_reason(matches): #this'll turn a list of matches preferences into a short sentence for display
    if not matches:
        return "It doesn't match your preference closely..."
    if len(matches) == 1:
        return "It matches your preference for " + matches[0] + "."
    return ("It matches your preference for "
            + ", ".join(matches[:-1]) + " and " +  matches[-1] + ".")

#============================================================================================================================================
# MAEVE: QUESTIONNAIRE INTERFACE
#============================================================================================================================================

# Ask the user questions about their beverage preferences.
def run_questionnaire():

    # Welcome the user to the beverage recommendation program.
    print("\n" + "=" * 65)
    print("             WELCOME TO THE BEVERAGE FINDER!")
    print("=" * 65)

    print("\nAnswer the following questions to find beverages that match your preferences.")

    # Ask the user what type of beverage they want.
    beverage_type = get_valid_input(
        "\nWould you like coffee or tea? ",
        VALID_CHOICES["type"]
    )

    # Ask about the user's preferred flavor.
    flavor = get_valid_input(
        "\nWhat flavor profile do you prefer (" +
        ", ".join(VALID_CHOICES["flavor"]) + ")? ",
        VALID_CHOICES["flavor"]
    )

    # Ask about sweetness.
    sweetness = get_valid_input(
        "\nHow sweet do you like your drink (low, moderate, high)? ",
        LEVELS
    )

    # Ask about bitterness.
    bitterness = get_valid_input(
        "\nHow bitter do you like your drink (low, moderate, high)? ",
        LEVELS
    )

    # Ask about caffeine.
    caffeine = get_valid_input(
        "\nWhat caffeine level do you prefer (low, moderate, high)? ",
        LEVELS
    )

    # Ask whether the user prefers hot or iced beverages.
    temperature = get_valid_input(
        "\nWould you prefer your drink hot or iced? ",
        VALID_CHOICES["temperature"]
    )

    # Store all answers in a dictionary for the recommendation system.
    preferences = {
        "type": beverage_type,
        "flavor": flavor,
        "sweetness": sweetness,
        "bitterness": bitterness,
        "caffeine": caffeine,
        "temperature": temperature
    }

    return preferences


# Display the user's highest-scoring beverage recommendations.
def display_recommendations(recommendations):

    print("\n" + "=" * 65)
    print("                 YOUR TOP RECOMMENDATIONS")
    print("=" * 65)

    # Check whether any recommendations were returned.
    if not recommendations:
        print("\nNo recommendations are currently available.")
        return

    # Display each recommended beverage.
    for number, (beverage, matches, score) in enumerate(recommendations, 1):

        print("\nRecommendation #" + str(number))
        print("-" * 65)

        # Display the beverage's name and matching score.
        print("Name: " + beverage.get_name())
        print("Match Score: " + str(score) + "/5")

        # Explain which preferences matched.
        print("Why this drink was recommended: " + build_reason(matches))

        # Display the remaining beverage information.
        print("\n" + str(beverage))

        print("-" * 65)


#============================================================================================================================================
# MAEVE: CREATIVE FEATURE - EXPLORE MORE
#============================================================================================================================================

# Randomly selects a beverage from the user's chosen category.
def surprise_me(beverage_list, beverage_type):

    print("\n" + "=" * 65)
    print("                    SURPRISE ME!")
    print("=" * 65)

    # Create a list containing only the user's selected beverage type.
    available_drinks = []

    for beverage in beverage_list:

        if beverage.get_type() == beverage_type:
            available_drinks.append(beverage)

    # Check whether any beverages are available.
    if not available_drinks:
        print("\nSorry, there are no beverages available.")
        return

    # Randomly select one beverage from the filtered list.
    surprise_drink = random.choice(available_drinks)

    # Display the randomly selected beverage.
    print("\nYour surprise beverage is...")
    print("-" * 65)

    print(str(surprise_drink))

    print("-" * 65)
    print("Enjoy your surprise drink!")


# Display additional beverages that match some of the user's preferences.
def explore_more(beverage_list, preferences):

    print("\n" + "=" * 65)
    print("                    EXPLORE MORE")
    print("=" * 65)

    # Retrieve the next-best matching beverages.
    additional_recommendations = get_more_matches(
        beverage_list,
        preferences,
        3
    )

    # Check whether additional recommendations exist.
    if not additional_recommendations:
        print("\nThere are no additional matching beverages to display.")
        return

    print("\nHere are some other beverages you might enjoy!")

    # Display each additional recommendation.
    for number, (beverage, matches, score) in enumerate(
        additional_recommendations, 1
    ):

        print("\nAdditional Recommendation #" + str(number))
        print("-" * 65)

        print("Name: " + beverage.get_name())
        print("Match Score: " + str(score) + "/5")
        print("Why you might enjoy it: " + build_reason(matches))

        print("-" * 65)


#============================================================================================================================================
# MAEVE: MAIN FUNCTION - CONNECTS THE QUESTIONNAIRE, RECOMMENDATIION SYSTEM,
# AND CREATIVE FEATURES.
#============================================================================================================================================


# Connect the questionnaire, recommendation system, and creative features.
def main():

    # Collect the user's beverage preferences.
    preferences = run_questionnaire()

    # Find the highest-scoring beverages.
    recommendations = get_top_matches(beverages, preferences)

    # Display the recommendations.
    display_recommendations(recommendations)

    # Continue offering additional features until the user exits.
    while True:

        print("\n" + "=" * 65)
        print("                    WHAT NEXT?")
        print("=" * 65)

        print("1. Surprise Me")
        print("2. Explore More")
        print("3. Exit")

        choice = get_valid_input(
            "\nPlease select an option (1, 2, or 3): ",
            ["1", "2", "3"]
        )

        # Run the Surprise Me feature.
        if choice == "1":
            surprise_me(beverages, preferences["type"])

        # Run the Explore More feature.
        elif choice == "2":
            explore_more(beverages, preferences)

        # Exit the program.
        elif choice == "3":
            print("\nThank you for using the Beverage Finder!")
            print("Enjoy your next cup of coffee or tea!")
            break


#============================================================================================================================================
# START THE PROGRAM
#============================================================================================================================================

if __name__ == "__main__":
    main()
