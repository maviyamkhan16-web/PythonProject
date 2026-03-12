print("----- Welcome to Mad Libs Generator -----")

choice = "yes"

while choice.lower() == "yes":

    print("\nFill the blanks with any random words\n")

    name = input("Enter a name: ")
    place = input("Enter a place: ")
    animal = input("Enter an animal: ")
    adjective = input("Enter an adjective: ")
    verb = input("Enter a verb (action): ")
    food = input("Enter a food item: ")

    print("\n----- Your Mad Libs Story -----\n")

    story = f"""
    One day {name} went to {place}.
    On the way, {name} saw a very {adjective} {animal}.
    Suddenly the {animal} started to {verb}.
    {name} was surprised and dropped their {food}.
    It turned out to be the funniest adventure ever!
    """

    print(story)

    choice = input("Do you want to play again? (yes/no): ")

print("\nThanks for playing Mad Libs!")