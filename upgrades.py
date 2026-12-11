# Defines all available upgrades, their prices, and their effects.
# Each upgrade can only be purchased once and has no prerequisites.
UPGRADE_TYPES = {
    # Allows plants to earn growth credits during Winter.
    "Greenhouse": {
        "price": 25000,
        "effect": "Trees grow during Winter",
        "winter_growth": True
    },

    # Fertilizer upgrades each provide an additional 25% leaf production.
    "Basic Fertilizer": {
        "price": 10000,
        "effect": "+25% leaf production",
        "production_bonus": 0.25
    },
    "Rich Compost": {
        "price": 25000,
        "effect": "+25% leaf production",
        "production_bonus": 0.25
    },
    "Growth Formula": {
        "price": 62500,
        "effect": "+25% leaf production",
        "production_bonus": 0.25
    },
    "Enriched Soil": {
        "price": 156250,
        "effect": "+25% leaf production",
        "production_bonus": 0.25
    },
    "Miracle Fertilizer": {
        "price": 390625,
        "effect": "+25% leaf production",
        "production_bonus": 0.25
    },

    # Irrigation upgrades each provide an additional 10% leaf production.
    "Basic Irrigation": {
        "price": 5000,
        "effect": "+10% leaf production",
        "production_bonus": 0.10
    },
    "Sprinkler System": {
        "price": 30000,
        "effect": "+10% leaf production",
        "production_bonus": 0.10
    },
    "Automated Irrigation": {
        "price": 150000,
        "effect": "+10% leaf production",
        "production_bonus": 0.10
    }
}


class Upgrades:
    # Initializes the upgrade manager with the shared economy.
    # A set tracks purchased upgrades without allowing duplicates.
    def __init__(self, economy):
        self.economy = economy
        self.purchased_upgrades = set()

    # Returns an upgrade's price if it exists and has not been purchased.
    # Returns None for invalid upgrades or upgrades already owned.
    def get_price(self, upgrade):
        if upgrade not in UPGRADE_TYPES:
            return False

        if upgrade in self.purchased_upgrades:
            return False

        return UPGRADE_TYPES[upgrade]["price"]

    # Attempts to purchase an upgrade using the player's leaf balance.
    # Returns True on success or False if the player cannot afford it.
    def purchase_upgrade(self, upgrade):
        price = self.get_price(upgrade)

        # Reject invalid upgrades and prevent duplicate purchases.
        if price is False:
            raise ValueError("Invalid or already purchased upgrade.")

        # Deduct leaves and record ownership only if payment succeeds.
        if self.economy.remove_leaves(price):
            self.purchased_upgrades.add(upgrade)
            return True

        return False

    # Calculates the combined production multiplier from purchased upgrades.
    # Bonuses stack additively, starting from 100% normal production.
    def get_production_multiplier(self):
        multiplier = 1.0

        # Only add bonuses from upgrades the player actually owns.
        for upgrade in self.purchased_upgrades:
            multiplier += UPGRADE_TYPES[upgrade].get("production_bonus", 0)

        # Return the final multiplier after checking all purchased upgrades.
        return multiplier