from plant import Plant
from garden import Garden

maple = Plant("Maple", 1, 1)
stage = maple.growth_stage # Creating a Maple plant with growth stage 1 and production rate of 1 unit per time unit
leaves = maple.produce(5) # Produces 5 units of leaves in 5 time units
print(leaves) # Output: 5

oak_stage_multiplier = {
        1: 1,
        2: 1.5,
        3: 1.8,
        4: 2.5,
        5: 3
    }
oak = Plant("Oak", 3, 2, oak_stage_multiplier)# Creating an Oak plant with growth stage 3 and production rate of 2 units per time unit
leaves = oak.produce(5) # Produces 20 units of leaves in 5 time units
print(leaves) #Output: 18.0

garden = Garden()
garden.add_plant(maple)
garden.add_plant(oak)
total_leaves = garden.total_production(5) #Calculates the total production of all plants in the garden over 5 time units
print(total_leaves) # Output: 23.0
garden.remove_plant(maple)
#garden.remove_plant(oak)
total_leaves_after_removal = garden.total_production(5) #Calculates the total production of all plants in the garden over 5 time units after removing the plants
print(total_leaves_after_removal) # Output: 18.0
