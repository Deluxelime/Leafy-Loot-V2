from plant import Plant
from garden import Garden
from economy import Economy
from shop import Shop
from game import Game
from plant_types import PLANT_TYPES

economy = Economy(10) # Creating an Economy instance with an initial balance of 10 leaves
shop = Shop(economy) # Creating a Shop instance with the economy
garden = Garden() # Creating a Garden instance

game = Game(economy, shop, garden) # Creating a Game instance with the economy, shop, and garden

while True:
    print(f"""Leaves: {game.economy.balance}
Elapsed time: {game.elapsed_time}

1. Buy Plant
2. Advance Time
3. View Garden
4. Exit

Choose an option: """)
    
    input_choice = input()

    match input_choice:
        case "1":
            print("Available plants to buy:")

            for species in PLANT_TYPES:
                price = shop.get_price(species)
                print(f"- {species}: {price} leaves")

            plant_species = input("Enter the species of the plant you want to buy: ")

            if plant_species not in PLANT_TYPES:
                print("Invalid plant species. Please choose from the available plants.")
                continue

            if game.buy_plant(plant_species):
                print(f"You purchased: {plant_species} sapling.")
            else:
                print(f"Not enough leaves to buy a {plant_species} plant.")

        case "2":
            try:
                time_units = int(input("Enter the number of time units to advance: "))
                if time_units < 0:
                    print("Please enter a non-negative integer.")
                    continue

            except ValueError:
                print("Please enter a valid integer.")
                continue

            leaves_collected = game.advance_time(time_units)
            print(f"You collected {leaves_collected} leaves.")

        case "3":
            if not game.garden.plants:
                print("Your garden is empty.")
            else:
                print("Your garden contains:")
                for plant in game.garden.plants:
                    print(f"- {plant.species} (Growth Stage: {plant.growth_stage})")

        case "4":
            break

        case _:
            print("Invalid option. Please try again.")