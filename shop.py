from plant import Plant
class Shop:
    def __init__(self, economy):
        self.economy = economy
        catalog = {
            "Maple": 5,
            "Oak": 10,
        }
        self.catalog = catalog # Store the catalog as an instance attribute

    def get_price(self, species):
        return self.catalog.get(species, None) # Returns the price of the specified plant species from the catalog

    def purchase_plant(self, species):
        price = self.get_price(species)
        if price is None:
            raise ValueError("Invalid plant species.")
        
        if self.economy.remove_leaves(price):
            return Plant(species, 1) # Returns a new Plant instance of the specified species with growth stage 1
        return None  # Not enough leaves to purchase the plant