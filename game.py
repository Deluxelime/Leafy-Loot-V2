class Game:
    # Initializes the game systems, seasonal settings, and elapsed time.
    def __init__(self, economy, shop, garden, upgrades, elapsed_time=0, current_season_index=0, season_duration=30):

        self.economy = economy
        self.shop = shop
        self.garden = garden
        self.upgrades = upgrades

        # Define the seasons and their effects on leaf production.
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

    # Attempts to purchase a plant and adds it to the garden if successful.
    def buy_plant(self, species):
        plant = self.shop.purchase_plant(species)

        if plant is not None:
            self.garden.add_plant(plant)
            return True

        return False

# Calculates leaf production using seasonal and purchased upgrade bonuses.
# Adds the resulting leaves to the player's balance.
    def _collect_leaves(self, time):
        leaves_collected = self.garden.total_production(time)

        # Apply the current season's production multiplier.
        current_season_multiplier = self.season_multipliers[self.get_current_season()]
        leaves_collected *= current_season_multiplier

        # Apply the combined bonuses from purchased upgrades.
        upgrade_multiplier = self.upgrades.get_production_multiplier()
        leaves_collected *= upgrade_multiplier

        # Add the final amount to the player's balance.
        self.economy.add_leaves(leaves_collected)
        return leaves_collected

    # Advances game time, updates the season, awards eligible growth
    # credits to plants, and collects leaves produced during the interval.
    def advance_time(self, time):
        if time < 0:
            raise ValueError("Time to advance cannot be negative.")

        previous_time = self.elapsed_time
        self.elapsed_time += time

        # Determine the current season using elapsed time.
        self.current_season_index = int(
            (self.elapsed_time // self.season_duration) % len(self.seasons)
        )

        # Count how many complete season boundaries were crossed.
        previous_seasons_elapsed = int(
            previous_time // self.season_duration
        )
        new_seasons_elapsed = int(
            self.elapsed_time // self.season_duration
        )

        seasons_passed = new_seasons_elapsed - previous_seasons_elapsed

        # Count completed seasons that qualify for plant growth.
        eligible_seasons = 0

        for season_number in range(previous_seasons_elapsed, new_seasons_elapsed):
            season_index = season_number % len(self.seasons)

            # Winter only contributes growth if Greenhouse has been purchased.
            if (
                self.seasons[season_index] != "Winter"
                or "Greenhouse" in self.upgrades.purchased_upgrades
            ):
                eligible_seasons += 1

        # Apply earned growth credits to every plant in the garden.
        for plant in self.garden.plants:
            plant.grow(eligible_seasons)

        # Collect leaves produced during the elapsed time.
        leaves_collected = self._collect_leaves(time)
        return leaves_collected

    # Manually awards leaves when the player shakes the tree.
    def shake_tree(self, amount=1):
        self.economy.add_leaves(amount)
        return amount

    # Returns the name of the currently active season.
    def get_current_season(self):
        return self.seasons[self.current_season_index]