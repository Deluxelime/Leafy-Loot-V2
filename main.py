from garden import Garden
from economy import Economy
from shop import Shop
from game import Game
from plant_types import PLANT_TYPES
from upgrades import Upgrades



# Initialize the core game systems with a shared economy.
# This console interface allows the game to run without Pygame.
economy = Economy(10)
shop = Shop(economy)
garden = Garden()
upgrades = Upgrades(economy)

game = Game(economy, shop, garden, upgrades)

# Main console loop. Displays the menu until the player chooses to exit.
while True:

    # Display the player's current balance, elapsed time, and menu options.
    print(f"""Leaves: {game.economy.balance}
Elapsed time: {game.elapsed_time}

1. Buy Plant
2. Advance Time
3. View Garden
4. Exit

Choose an option: """)

    input_choice = input()

    # Process the player's selected menu option.
    match input_choice:

        # Display available plants and attempt to purchase the selected species.
        case "1":
            print("Available plants to buy:")

            for species in PLANT_TYPES:
                price = shop.get_price(species)
                print(f"- {species}: {price} leaves")

            plant_species = input(
                "Enter the species of the plant you want to buy: "
            )

            # Reject species that do not exist in the plant catalog.
            if plant_species not in PLANT_TYPES:
                print("Invalid plant species. Please choose from the available plants.")
                continue

            # Purchase the plant if the player has enough leaves.
            if game.buy_plant(plant_species):
                print(f"You purchased: {plant_species} sapling.")
            else:
                print(f"Not enough leaves to buy a {plant_species} plant.")

        # Advance game time and collect leaves produced during that interval.
        case "2":
            try:
                time_units = int(
                    input("Enter the number of time units to advance: ")
                )

                # Prevent negative time values.
                if time_units < 0:
                    print("Please enter a non-negative integer.")
                    continue

            except ValueError:
                # Handle inputs that cannot be converted into integers.
                print("Please enter a valid integer.")
                continue

            leaves_collected = game.advance_time(time_units)
            print(f"You collected {leaves_collected} leaves.")

        # Display all plants currently owned and their growth stages.
        case "3":
            if not game.garden.plants:
                print("Your garden is empty.")
            else:
                print("Your garden contains:")

                for plant in game.garden.plants:
                    print(
                        f"- {plant.species} "
                        f"(Growth Stage: {plant.growth_stage})"
                    )

        # Exit the console game.
        case "4":
            break

        # Handle unrecognized menu selections.
        case _:
            print("Invalid option. Please try again.")
