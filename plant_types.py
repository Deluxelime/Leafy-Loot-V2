# Defines how much leaf production increases at each growth stage.
# All plants begin at Stage 1 and can grow up to Stage 5.
STAGE_MULTIPLIERS = {
    1: 1.00,
    2: 1.05,
    3: 1.10,
    4: 1.15,
    5: 1.20
}

# Defines each plant species' base price, production rate, and growth multipliers.
# Using .copy() gives each species its own multiplier dictionary,
# allowing individual growth curves to be customized without affecting others.
PLANT_TYPES = {
    "Maple": {
        "price": 5,
        "production_rate": 1,
        "stage_multiplier": STAGE_MULTIPLIERS.copy()
    },
    "Oak": {
        "price": 100,
        "production_rate": 15,
        "stage_multiplier": STAGE_MULTIPLIERS.copy()
    },
    "Willow": {
        "price": 1000,
        "production_rate": 118,
        "stage_multiplier": STAGE_MULTIPLIERS.copy()
    },
    "Ginkgo": {
        "price": 7500,
        "production_rate": 680,
        "stage_multiplier": STAGE_MULTIPLIERS.copy()
    },
    "Ancient Banyan": {
        "price": 50000,
        "production_rate": 3500,
        "stage_multiplier": STAGE_MULTIPLIERS.copy()
    },
    "Crystal Tree": {
        "price": 500000,
        "production_rate": 27000,
        "stage_multiplier": STAGE_MULTIPLIERS.copy()
    },
    "Spirit Blossom": {
        "price": 2000000,
        "production_rate": 83000,
        "stage_multiplier": STAGE_MULTIPLIERS.copy()
    }
}
