class Plant:
    default_stage_multiplier = {
        1: 1,
        2: 1.5,
        3: 2,
        4: 2.5,
        5: 3
    }
    def __init__(self, species,growth_stage,production_rate, stage_multiplier=None):
        self.species = species
        self.growth_stage = growth_stage
        self.production_rate = production_rate
        self.stage_multiplier = stage_multiplier
        if stage_multiplier is None:
            self.stage_multiplier = self.default_stage_multiplier

    def produce(self, time):
        multiplier = self.stage_multiplier[self.growth_stage]
        return self.production_rate * time * multiplier