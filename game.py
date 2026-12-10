class Game:
    def __init__(self, economy, shop, garden, elapsed_time=0,
        current_season_index=0, season_duration=30):

        self.economy = economy
        self.shop = shop
        self.garden = garden

        self.seasons = ["Spring", "Summer", "Fall", "Winter"]
        self.season_multipliers = {
            "Spring": 1.0,
            "Summer": 1.25,
            "Fall": 1.0,
            "Winter": 0.5
        }
        self.current_season_index = current_season_index
        self.season_duration = season_duration

        if elapsed_time < 0:
            raise ValueError("Elapsed time cannot be negative.")

        self.elapsed_time = elapsed_time
        

    def buy_plant(self, species):
        plant = self.shop.purchase_plant(species)
        if plant is not None:
            self.garden.add_plant(plant)
            return True
        return False

    def _collect_leaves(self, time):
        leaves_collected = self.garden.total_production(time)
        current_season_multiplier = self.season_multipliers[self.get_current_season()]
        leaves_collected *= current_season_multiplier
        self.economy.add_leaves(leaves_collected)
        return leaves_collected

    def advance_time(self, time):
        if time < 0:
            raise ValueError("Time to advance cannot be negative.")
        previous_time = self.elapsed_time
        self.elapsed_time += time

        self.current_season_index = (
        self.elapsed_time // self.season_duration
        ) % len(self.seasons)

        previous_seasons_elapsed = previous_time // self.season_duration
        new_seasons_elapsed = self.elapsed_time // self.season_duration
        seasons_passed = new_seasons_elapsed - previous_seasons_elapsed
        print(f"Seasons passed: {seasons_passed}")

        eligible_seasons = 0
        for season_number in range(previous_seasons_elapsed, new_seasons_elapsed):
            season_index = season_number % len(self.seasons)

            if self.seasons[season_index] != "Winter":
                eligible_seasons +=1

        for plant in self.garden.plants:
            plant.grow(eligible_seasons)

        leaves_collected = self._collect_leaves(time)
        return leaves_collected
        

    def shake_tree(self, amount=1):
        self.economy.add_leaves(amount)
        return amount  # Return the number of leaves collected from shaking the tree

    def get_current_season(self):
        return self.seasons[self.current_season_index]