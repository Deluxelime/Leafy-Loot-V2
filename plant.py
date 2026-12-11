from plant_types import PLANT_TYPES


class Plant:
    # Initializes a plant using its species, growth stage, and accumulated
    # eligible seasons. Retrieves production information from PLANT_TYPES.
    def __init__(self, species, growth_stage, eligible_seasons_passed=0):
        self.species = species
        self.growth_stage = growth_stage

        plant_info = PLANT_TYPES.get(species, {})
        self.eligible_seasons_passed = eligible_seasons_passed

        # Number of eligible seasons required to reach the next growth stage.
        # Later stages require progressively more seasons.
        self.growth_requirements = {
            1: 1,
            2: 2,
            3: 3,
            4: 4
        }

        # Reject species that are not defined in the plant catalog.
        if not plant_info:
            raise ValueError(f"Invalid plant species: {species}")

        self.production_rate = plant_info["production_rate"]
        self.stage_multiplier = plant_info["stage_multiplier"]

    # Calculates leaf production based on time, base production rate,
    # and the plant's current growth-stage multiplier.
    def produce(self, time):
        multiplier = self.stage_multiplier[self.growth_stage]
        return self.production_rate * time * multiplier

    # Advances the plant through growth stages based on eligible seasons.
    # Any unused season credits are saved toward the next growth stage.
    def grow(self, seasons_earned):
        self.eligible_seasons_passed += seasons_earned

        # Continue advancing stages while enough season credits remain.
        # A plant can advance multiple stages if several seasons are earned.
        while (
            self.growth_stage < 5
            and self.eligible_seasons_passed
            >= self.growth_requirements[self.growth_stage]
        ):
            # Spend the required season credits and advance one stage.
            self.eligible_seasons_passed -= (
                self.growth_requirements[self.growth_stage]
            )
            self.growth_stage += 1

