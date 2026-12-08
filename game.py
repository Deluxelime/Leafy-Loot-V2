class Game:
    def __init__(self, economy, shop, garden, elapsed_time=0):
        self.economy = economy
        self.shop = shop
        self.garden = garden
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
        self.economy.add_leaves(leaves_collected)
        return leaves_collected

    def advance_time(self, time):
        if time < 0:
            raise ValueError("Time to advance cannot be negative.")
        self.elapsed_time += time
        leaves_collected = self._collect_leaves(time)
        return leaves_collected

    def shake_tree(self, amount=1):
        self.economy.add_leaves(amount)
        return amount  # Return the number of leaves collected from shaking the tree