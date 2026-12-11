from plant import Plant
from plant_types import PLANT_TYPES


class Shop:
    # Initializes the shop with the shared economy and tracks
    # how many times each plant species has been purchased.
    def __init__(self, economy):
        self.economy = economy
        self.purchase_counts = {}

    # Calculates the current price of a plant species.
    # Each purchase increases that species' next price by 25%,
    # compounding with every additional purchase.
    def get_price(self, species):
        if species not in PLANT_TYPES:
            return None

        return (PLANT_TYPES[species]["price"]* 1.25 ** self.purchase_counts.get(species, 0))

    # Attempts to purchase a plant using the player's leaf balance.
    # Returns a new Stage 1 Plant on success or None if unaffordable.
    def purchase_plant(self, species):
        price = self.get_price(species)

        # Reject species that are not listed in the plant catalog.
        if price is None:
            raise ValueError("Invalid plant species.")

        # Deduct the price before recording the successful purchase.
        if self.economy.remove_leaves(price):

            # Increase this species' purchase count for future pricing.
            self.purchase_counts[species] = (
                self.purchase_counts.get(species, 0) + 1
            )

            # Create the purchased plant. Game handles adding it to Garden.
            return Plant(species, 1)

        # Leave the purchase count unchanged if the player cannot afford it.
        return None
