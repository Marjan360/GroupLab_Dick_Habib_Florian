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



#SELF-TESTS (NOTE: delete this part after Maeve's questionnaire is connected.)
#****************************************************************************

if __name__ == "__main__":
    tea = {"type": "tea", "flavor": "floral", "sweetness": "low",
           "bitterness": "low", "caffeine": "low", "temperature": "hot"}


    
    #coffee is excluded when the user picks tea
    scored = score_beverages(beverages, tea)
    assert scored and all(b.get_type() == "tea" for b, _, _ in scored)

    #scores are all calc. correctly
    scores = {b.get_name(): s for b, _, s in scored}
    assert scores["Chamomile"] == 5
    assert scores["Peppermint Tea"] == 4

    
    #hot, low-caff. tea needs to rank above iced, high-caff. tea
    names = [b.get_name() for b, _, _ in rank_beverages(scored)]
    assert names.index("Chamomile") < names.index("High-Caffeine Iced Tea")

    #the ties produce multiple top matches
    tie = dict(tea, flavor="chocolate")
    top = get_top_matches(beverages, tie)
    top_names = {b.get_name() for b, _, _ in top}
    assert len(top) > 1 and len({s for _, _, s in top}) == 1
    assert {"Chamomile", "Genmaicha", "Peppermint Tea"} <= top_names

    #both types CAN BE recommended
    coffee = dict(tea, type="coffee", flavor="creamy")
    coffee_top = get_top_matches(beverages, coffee)
    assert coffee_top and all(b.get_type() == "coffee" for b, _, _ in coffee_top)

    
    #the EXPLORE MORE function should exclude top matches AND AND AND only shows scores > 0
    more = get_more_matches(beverages, tea)
    assert more and "Chamomile" not in [b.get_name() for b, _, _ in more]
    assert all(0 < s < 5 for _, _, s in more)






    #ALAS! 
    print("All recommender tests passed.\n")
    for b, m, s in get_top_matches(beverages, tea):
        print(f"Top match: {b.get_name()} (score {s}/5) - {build_reason(m)}")
    for b, m, s in more:
        print(f"Also try:  {b.get_name()} (score {s}/5) - {build_reason(m)}")

#============================================================================================================================================
# MAEVE: CREATIVE FEATURE - EXPLORE MORE
#============================================================================================================================================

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
