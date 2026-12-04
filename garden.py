class Garden:
    def __init__(self):
        self.plants = []

    def add_plant(self, plant):
        self.plants.append(plant)

    def remove_plant(self, plant):
        if plant in self.plants:
            self.plants.remove(plant)

    def total_production(self, time): # Calculates the total production of all plants in the garden over a given time period
        total = 0
        for plant in self.plants:
            total += plant.produce(time)
        return total