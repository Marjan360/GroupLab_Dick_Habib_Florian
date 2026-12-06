
# Name: Maeve Florian
# Date: 5/12/2026
# Course: CSC 157 Python Computer Science I
# Lab: Group [4 - Maeve]

# For this lab, I was assigned with building the user interface and creative feature portion of the program.
# The creative feature allows for the user to ask for a random drink from the category they chose. These two types
# are defined as coffee or tea. I also built a secondary feature which allows the user to view additional beverages
# which did not receive the highest matching score, but may still meet their preferences.



import random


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
        "\nWhat flavor profile do you prefer? " +
        ", ".join(VALID_CHOICES["flavor"]) + ": ",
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


# CREATIVE FEATURE: SURPRISE ME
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


# EXPLORE MORE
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


# Start the program.
if __name__ == "__main__":
    main()
