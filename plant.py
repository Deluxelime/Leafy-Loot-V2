from plant_types import PLANT_TYPES
class Plant:
    def __init__(self, species,growth_stage, eligible_seasons_passed=0):
        self.species = species
        self.growth_stage = growth_stage
        plant_info = PLANT_TYPES.get(species, {})
        self.eligible_seasons_passed = eligible_seasons_passed
        self.growth_requirements = {
        1: 1,
        2: 2,
        3: 3,
        4: 4
        }

        if not plant_info:
            raise ValueError(f"Invalid plant species: {species}")
        
        self.production_rate = plant_info["production_rate"]
        self.stage_multiplier = plant_info["stage_multipliers"]

    def produce(self, time):
        multiplier = self.stage_multiplier[self.growth_stage]
        return self.production_rate * time * multiplier

    def grow(self, seasons_earned):
        self.eligible_seasons_passed += seasons_earned
        while (self.growth_stage < 5 and self.eligible_seasons_passed >= self.growth_requirements[self.growth_stage]):
            self.eligible_seasons_passed -= self.growth_requirements[self.growth_stage]
            self.growth_stage += 1
