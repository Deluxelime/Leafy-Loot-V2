from plant import Plant
from garden import Garden
from economy import Economy
from shop import Shop
from game import Game

maple = Plant("Maple", 1)
oak = Plant("Oak", 3)

print(maple.produce(5))  # Expected: 5
print(oak.produce(5))    # Expected: 20


economy = Economy(10) # Creating an Economy instance with an initial balance of 10 leaves
economy.add_leaves(15) # Adding 15 leaves to the economy
print(economy.balance) # Output: 25
print(economy.can_afford(20)) # Checks if the economy can afford to spend 20 leaves, Output: True
print(economy.remove_leaves(20)) # Removing 20 leaves from the economy, Output: True
print(economy.remove_leaves(10)) # Attempting to remove 10 leaves from the economy, which is more than the current balance, Output: False
print(economy.balance) # Output: 5

economy = Economy(5) # Creating an Economy instance with an initial balance of 5 leaves
shop = Shop(economy) # Creating a Shop instance with the economy
garden = Garden() # Creating a Garden instance
oak = shop.purchase_plant("Oak") # Attempting to purchase an Oak plant from shop
if oak is not None:
    garden.add_plant(oak) # Adding the purchased Oak plant to the garden
print(economy.balance) # Output: 0
garden_total_after_purchase = garden.total_production(5) #Calculates the total production of all plants in the garden over 5 time units after purchasing the Oak plant
print(garden_total_after_purchase) # Output: 10

garden = Garden() # Creating a new Garden instance
garden.add_plant(Plant("Maple", 1)) # Adding a Maple plant with growth stage 1 to the garden
economy = Economy(0) # Creating a new Economy instance with balance of 0 leaves
economy.add_leaves(garden.total_production(5)) # Adding the total production of the garden over 5 time units to the economy
print(economy.balance) # Output: 5

game = Game(economy, shop, garden) # Creating a Game instance with the economy, shop, and garden
game.economy = Economy(10) # Resetting the economy balance to 10 leaves
game.shop = Shop(game.economy) # Resetting the shop with the new economy
game.garden = Garden() # Resetting the garden
game.buy_plant("Oak") # Attempting to buy an Oak plant through the game
print(game.economy.balance) # Output: 0
print(game.garden.total_production(5)) # Output: 10
print(game.buy_plant("Oak")) # Attempting to buy an Oak plant through the game, Output: False (not enough leaves to purchase)
print(game.economy.balance) # Output: 0
print(game.garden.total_production(5)) # Output: 10


economy = Economy(10) # Creating a new Economy instance with balance of 10 leaves
shop = Shop(economy) # Creating a new Shop instance with the economy
garden = Garden() # Creating a new Garden instance
game = Game(economy, shop, garden) # Creating a new Game instance with the economy, shop, and garden
game.buy_plant("Oak") # Attempting to buy an Oak plant through the game
game.advance_time(5) # Advancing the game time by 5 units and collecting leaves produced by the plants in the garden
game.buy_plant("Oak") # Attempting to buy another Oak plant through the game
game.advance_time(5) # Advancing the game time by another 5 units and collecting leaves produced by the plants in the garden
print(game.economy.balance) # Output: 20