from plant_types import PLANT_TYPES
class Plant:
    def __init__(self, species,growth_stage):
        self.species = species
        self.growth_stage = growth_stage
        plant_info = PLANT_TYPES.get(species, {})

        if not plant_info:
            raise ValueError(f"Invalid plant species: {species}")
        
        self.production_rate = plant_info["production_rate"]
        self.stage_multiplier = plant_info["stage_multipliers"]

    def produce(self, time):
        multiplier = self.stage_multiplier[self.growth_stage]
        return self.production_rate * time * multiplier