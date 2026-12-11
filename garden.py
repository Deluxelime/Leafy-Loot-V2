class Garden:
    # Initializes an empty collection of plants.
    def __init__(self):
        self.plants = []

    # Adds a plant to the garden.
    def add_plant(self, plant):
        self.plants.append(plant)

    # Removes a plant from the garden if it exists.
    def remove_plant(self, plant):
        if plant in self.plants:
            self.plants.remove(plant)

    # Calculates the combined leaf production of all plants
    # over the specified amount of time.
    def total_production(self, time):
        total = 0
        for plant in self.plants:
            total += plant.produce(time)
        return total
