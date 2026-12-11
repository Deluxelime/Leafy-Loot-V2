"""Regression tests for Leafy Loot V2.

Run from the project directory with: python -m unittest -v test
"""

import unittest

from plant import Plant
from garden import Garden
from economy import Economy
from shop import Shop
from game import Game
from plant_types import PLANT_TYPES
from upgrades import Upgrades, UPGRADE_TYPES


# --------------------------------------------------
# PLANT TESTS
# Tests leaf production, growth multipliers,
# growth progression, and maximum growth stage.
# --------------------------------------------------

class TestPlant(unittest.TestCase):
    # Existing Plant tests
    def test_maple_base_production(self):
        maple = Plant("Maple", 1)
        self.assertEqual(maple.produce(5), 5)

    def test_oak_base_production(self):
        oak = Plant("Oak", 1)
        self.assertEqual(oak.produce(5), 75)

    def test_growth_stage_multiplier(self):
        maple = Plant("Maple", 2)
        self.assertAlmostEqual(maple.produce(5), 5.25)

    def test_grow_multiple_stages(self):
        maple = Plant("Maple", 1)
    
        maple.grow(3)

        self.assertEqual(maple.growth_stage, 3)
        self.assertEqual(maple.eligible_seasons_passed, 0)

    def test_growth_stage_cap(self):
        oak = Plant("Oak", 4)

        oak.grow(20)
        self.assertEqual(oak.growth_stage, 5)
        oak.grow(20)
        self.assertEqual(oak.growth_stage, 5)


# --------------------------------------------------
# GARDEN TESTS
# Tests adding, removing, and calculating
# production across multiple plants.
# --------------------------------------------------

class TestGarden(unittest.TestCase):
    # Existing Garden tests
    def test_add_and_total_production(self):
        garden = Garden()
        garden.add_plant(Plant("Maple", 1))
        garden.add_plant(Plant("Oak", 1))
        self.assertEqual(len(garden.plants), 2)
        self.assertEqual(garden.total_production(5), 80)

    def test_empty_garden_produces_nothing(self):
        garden = Garden()
        self.assertEqual(garden.total_production(5), 0)

    def test_remove_plant(self):
        garden = Garden()
        maple = Plant("Maple", 1)
        oak = Plant("Oak", 1)
        garden.add_plant(maple)
        garden.add_plant(oak)
        garden.remove_plant(maple)
        self.assertEqual(len(garden.plants), 1)
        self.assertEqual(garden.total_production(5), 75)


# --------------------------------------------------
# ECONOMY TESTS
# Tests leaf transactions, affordability,
# and protection against overspending.
# --------------------------------------------------

class TestEconomy(unittest.TestCase):
    # Existing Economy tests

    def test_add_leaves(self):
        economy = Economy(10)
        economy.add_leaves(15)
        self.assertEqual(economy.balance, 25)

    def test_spend_leaves(self):
        economy = Economy(10)
        self.assertTrue(economy.remove_leaves(5))
        self.assertEqual(economy.balance, 5)

    def test_cannot_overspend(self):
        economy = Economy(10)
        self.assertFalse(economy.remove_leaves(11))
        self.assertEqual(economy.balance, 10)

    def test_can_afford(self):
        economy = Economy(10)
        self.assertTrue(economy.can_afford(10))
        self.assertFalse(economy.can_afford(11))


# --------------------------------------------------
# SHOP TESTS
# Tests plant prices, successful purchases,
# insufficient funds, and price increases.
# --------------------------------------------------

class TestShop(unittest.TestCase):
    # Existing Shop tests

    def test_prices(self):
        shop = Shop(Economy(10))
        self.assertEqual(shop.get_price("Maple"), 5)
        self.assertEqual(shop.get_price("Oak"), 100)

    def test_purchase_deducts_balance(self):
        economy = Economy(10)
        shop = Shop(economy)
        plant = shop.purchase_plant("Maple")
        self.assertIsInstance(plant, Plant)
        self.assertEqual(plant.species, "Maple")
        self.assertEqual(plant.growth_stage, 1)
        self.assertEqual(economy.balance, 5)

    def test_unaffordable_purchase(self):
        economy = Economy(0)
        shop = Shop(economy)
        self.assertIsNone(shop.purchase_plant("Oak"))
        self.assertEqual(economy.balance, 0)

    def test_invalid_species(self):
        shop = Shop(Economy(10))
        with self.assertRaises(ValueError):
            shop.purchase_plant("NotAPlant")

    def test_price_increase(self):
        # Begin with enough leaves to purchase one Oak.
        economy = Economy(100)
        shop = Shop(economy)

        # The first Oak costs 100 leaves and should succeed.
        self.assertIsInstance(shop.purchase_plant("Oak"), Plant)

        # The next Oak costs 125 leaves after the 25% increase.
        self.assertEqual(shop.get_price("Oak"), 125)

        # The balance is now zero, so a second purchase must fail.
        self.assertIsNone(shop.purchase_plant("Oak"))



# --------------------------------------------------
# GAME TESTS
# Tests purchasing, manual harvesting,
# elapsed time, seasonal changes, and plant growth.
# --------------------------------------------------

class TestGame(unittest.TestCase):
    # Existing Game tests
    def setUp(self):
        economy = Economy(10)
        shop = Shop(economy)
        garden = Garden()
        upgrades = Upgrades(economy)
        self.game = Game(economy, shop, garden, upgrades)

    def test_buy_plant_adds_to_garden(self):
        self.assertTrue(self.game.buy_plant("Maple"))
        self.assertEqual(len(self.game.garden.plants), 1)
        self.assertEqual(self.game.economy.balance, 5)

    def test_buy_plant_insufficient_funds(self):
        # Maple costs 5 leaves, so the first purchase succeeds.
        self.assertTrue(self.game.buy_plant("Maple"))

        # Only 5 leaves remain, so Oak (100 leaves) is unaffordable.
        self.assertFalse(self.game.buy_plant("Oak"))

        # Only Maple should have been added to the garden.
        self.assertEqual(len(self.game.garden.plants), 1)

    def test_shake_tree(self):
        self.assertEqual(self.game.shake_tree(), 1)
        self.assertEqual(self.game.economy.balance, 11)

    def test_advance_time_collects_leaves(self):
        self.game.buy_plant("Maple")
        self.assertEqual(self.game.advance_time(5), 5)
        self.assertEqual(self.game.elapsed_time, 5)
        self.assertEqual(self.game.economy.balance, 10)

    def test_negative_advance_is_rejected(self):
        with self.assertRaises(ValueError):
            self.game.advance_time(-1)

    def test_season_changes_and_wraps(self):
        self.assertEqual(self.game.get_current_season(), "Spring")
        self.game.advance_time(30)
        self.assertEqual(self.game.get_current_season(), "Summer")
        self.game.advance_time(60)
        self.assertEqual(self.game.get_current_season(), "Winter")
        self.game.advance_time(30)
        self.assertEqual(self.game.get_current_season(), "Spring")

    def test_skipping_season_boundaries(self):
        self.game.advance_time(95)
        self.assertEqual(self.game.get_current_season(), "Winter")
        self.game.advance_time(55)
        self.assertEqual(self.game.get_current_season(), "Summer")

    def test_automated_stage_advancing(self):
        maple = Plant("Maple", 1)
        self.game.garden.add_plant(maple)
        self.game.advance_time(240)
        self.assertEqual(maple.growth_stage, 4)

    def test_automated_winter_skip(self):
        self.game.advance_time(90)
        maple = Plant("Maple", 3)
        self.game.garden.add_plant(maple)
        self.game.advance_time(30)
        self.assertEqual(maple.growth_stage, 3)
        self.game.advance_time(90)
        self.assertEqual(maple.growth_stage, 4)



if __name__ == "__main__":
    unittest.main(verbosity=2)