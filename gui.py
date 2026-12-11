import pygame
from game import Game
from shop import Shop
from garden import Garden
from economy import Economy
from plant_types import PLANT_TYPES
from upgrades import Upgrades, UPGRADE_TYPES

# Initialize the core game systems using a shared Economy instance.
# This ensures that purchases and leaf production affect the same balance.
economy = Economy(10)
shop = Shop(economy)
garden = Garden()
upgrades = Upgrades(economy)

game = Game(economy, shop, garden, upgrades)


# Counts how many plants of a particular species are in the garden.
def count_trees(species):
    return sum(1 for plant in game.garden.plants if plant.species == species)


# Calculates the combined production of all owned plants of a species.
# Includes each plant's current growth-stage multiplier.
def get_species_production(species):
    return sum(
        plant.produce(1)
        for plant in game.garden.plants
        if plant.species == species
    )


# --------------------------------------------------
# PYGAME INITIALIZATION
# --------------------------------------------------

# Initialize Pygame, the game window, frame clock, and fonts.
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Leafy Loot V2")

clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)
shop_font = pygame.font.Font(None, 26)

# --------------------------------------------------
# SEASONAL BACKGROUND MUSIC
# --------------------------------------------------

# Associates each season with its background music.
SEASON_MUSIC = {
    "Spring": "assets/music/spring.opus",
    "Summer": "assets/music/summer.opus",
    "Fall": "assets/music/fall.opus",
    "Winter": "assets/music/winter.opus"
}

# Track the last season whose music was played.
# None ensures the first song starts when the game launches.
previous_music_season = None

# Set background music volume to 25%.
pygame.mixer.music.set_volume(0.25)

# --------------------------------------------------
# SHOP CONFIGURATION
# --------------------------------------------------

# Track which shop tab the player is currently viewing.
shop_tab = "trees"

# Split the wider sidebar into two equally sized tabs.
trees_tab_rect = pygame.Rect(480, 100, 160, 40)
upgrades_tab_rect = pygame.Rect(640, 100, 160, 40)

# Configure the scrollable shop area.
# Each shop item has a fixed height and spacing.
shop_scroll = 0
shop_item_height = 125
shop_item_gap = 25

# Store clickable purchase buttons for plants and upgrades.
shop_buttons = {}
upgrade_buttons = {}

# Define the visible shop area inside the wider sidebar.
shop_view_rect = pygame.Rect(480, 150, 320, 450)

# Calculate the shop's total content height and maximum scroll distance.
# This prevents scrolling beyond the first or last item.
total_height = (
    len(PLANT_TYPES) * shop_item_height
    + (len(PLANT_TYPES) - 1) * shop_item_gap
)

max_scroll = max(0, total_height - shop_view_rect.height)


# --------------------------------------------------
# GARDEN CONFIGURATION
# --------------------------------------------------

# Define the garden and wider sidebar areas.
garden_rect = pygame.Rect(30, 100, 400, 400)
sidebar_rect = pygame.Rect(480, 0, 320, 600)

# Define the clickable tree using a trunk rectangle and foliage circle.
tree_rect = pygame.Rect(0, 0, 20, 100)
tree_radius = 60
tree_center = garden_rect.center
tree_rect.midtop = tree_center

# Retrieve the starting season and its remaining duration.
current_season = game.get_current_season()
remaining_time = game.season_duration - (
    game.elapsed_time % game.season_duration
)

# --------------------------------------------------
# SEASONAL COLOR PALETTES
# --------------------------------------------------

# Defines garden, foliage, and trunk colors for each season.
# The GUI selects the appropriate palette based on the current season.
SEASON_PALETTES = {
    "Spring": {
        "garden": (148, 200, 120),
        "foliage": (119, 185, 107),
        "trunk": (139, 90, 60),
        "sidebar": (227, 239, 217),
    },
    "Summer": {
        "garden": (122, 191, 100),
        "foliage": (54, 139, 72),
        "trunk": (139, 90, 60),
        "sidebar": (247, 237, 199),
    },
    "Fall": {
        "garden": (198, 155, 96),
        "foliage": (204, 112, 62),
        "trunk": (120, 80, 57),
        "sidebar": (243, 223, 198),
    },
    "Winter": {
        "garden": (187, 214, 223),
        "foliage": (221, 233, 238),
        "trunk": (115, 93, 85),
        "sidebar": (229, 240, 245),
    }
}

# --------------------------------------------------
# MAIN GAME LOOP
# --------------------------------------------------

running = True

while running:

    # Calculate elapsed time since the previous frame.
    # Advancing the game by delta_time allows continuous leaf production.
    delta_time = clock.tick(60) / 1000.0
    game.advance_time(delta_time)

    # Play the appropriate background music when the season changes.
    current_season = game.get_current_season()

    if current_season != previous_music_season:
        pygame.mixer.music.load(SEASON_MUSIC[current_season])

        # Loop the selected track until the next season begins.
        pygame.mixer.music.play(-1)

        # Remember which season's music is currently playing.
        previous_music_season = current_season

    # Rebuild the purchase button positions using the current scroll offset.
    # Every species in PLANT_TYPES automatically receives a button.
    shop_buttons.clear()

    for index, species in enumerate(PLANT_TYPES):
        y = (
            shop_view_rect.y
            + index * (shop_item_height + shop_item_gap)
            - shop_scroll
        )

        shop_buttons[species] = pygame.Rect(495, y + 65, 290, 40)

    
    # Rebuild upgrade purchase buttons using the current scroll offset.
    upgrade_buttons.clear()

    for index, upgrade in enumerate(UPGRADE_TYPES):
        # Calculate the vertical position of each upgrade.
        y = (
            shop_view_rect.y
            + index * (shop_item_height + shop_item_gap)
            - shop_scroll
        )

        # Store the clickable rectangle for this upgrade.
        upgrade_buttons[upgrade] = pygame.Rect(495, y + 65, 290, 40)


    # --------------------------------------------------
    # EVENT HANDLING
    # --------------------------------------------------

    # Process window, keyboard, mouse-click, and scroll-wheel events.
    for event in pygame.event.get():

        # Close the game when the player exits the window.
        if event.type == pygame.QUIT:
            running = False

        # Handle keyboard shortcuts for manual harvesting and buying Maple.
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                leaves_collected = game.shake_tree()
                print(f"Tree shaken, {leaves_collected} leaves collected.")

            elif event.key == pygame.K_b:
                if game.buy_plant("Maple"):
                    print("You purchased: Maple sapling.")
                else:
                    print("Not enough leaves!")

        # Handle shop tab selection, tree purchases, and manual harvesting.
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:

                # Switch to the Trees tab.
                if trees_tab_rect.collidepoint(event.pos):
                    shop_tab = "trees"
                    shop_scroll = 0

                # Switch to the Upgrades tab.
                elif upgrades_tab_rect.collidepoint(event.pos):
                    shop_tab = "upgrades"
                    shop_scroll = 0

                # Only allow plant purchases while viewing the Trees tab.
                elif shop_tab == "trees":
                    if shop_view_rect.collidepoint(event.pos):

                        for species, rect in shop_buttons.items():
                            if rect.collidepoint(event.pos):

                                if game.buy_plant(species):
                                    print(f"You purchased: {species} sapling.")
                                else:
                                    print("Not enough leaves!")

                                    break

                # Only allow upgrade purchases while viewing the Upgrades tab.
                elif shop_tab == "upgrades":
                    if shop_view_rect.collidepoint(event.pos):

                        # Check which upgrade button the player clicked.
                        for upgrade, rect in upgrade_buttons.items():
                            if rect.collidepoint(event.pos):

                                # Prevent purchasing an upgrade that's already owned.
                                if upgrade in game.upgrades.purchased_upgrades:
                                    print(f"You already own: {upgrade}.")

                                # Attempt to purchase the selected upgrade.
                                elif game.upgrades.purchase_upgrade(upgrade):
                                    print(f"You purchased: {upgrade}.")

                                else:
                                    print("Not enough leaves!")

                                # Stop checking buttons after finding the clicked upgrade.
                                break

                # Allow the player to shake the garden tree for leaves.
                if tree_rect.collidepoint(event.pos) or (
                    pygame.Vector2(event.pos)
                    - pygame.Vector2(tree_center)
                ).length() <= tree_radius:

                    leaves_collected = game.shake_tree()
                    print(f"Tree shaken! +{leaves_collected}")

        # Scroll vertically through the shop while respecting its boundaries.
        if event.type == pygame.MOUSEWHEEL:
                    # Use the number of items in the active shop tab.
            if shop_tab == "trees":
                item_count = len(PLANT_TYPES)
            else:
                item_count = len(UPGRADE_TYPES)

            # Calculate the maximum allowed scroll distance.
            total_height = (
                item_count * (shop_item_height + shop_item_gap)
                - shop_item_gap
            )
            max_scroll = max(0, total_height - shop_view_rect.height)

            # Keep scrolling within the valid range.
            shop_scroll -= event.y * 30
            shop_scroll = max(0, min(shop_scroll, max_scroll))

    # --------------------------------------------------
    # DRAW BACKGROUND AND GARDEN
    # --------------------------------------------------

    # Retrieve the current season and its corresponding color palette.
    # This must happen before drawing anything that uses seasonal colors.
    current_season = game.get_current_season()
    palette = SEASON_PALETTES[current_season]

    # Fill the window with the current season's garden color.
    screen.fill(palette["garden"])

    # Draw the shop sidebar using the current season's complementary color.
    pygame.draw.rect(screen, palette["sidebar"], sidebar_rect)

    # --------------------------------------------------
    # DRAW SHOP TABS
    # --------------------------------------------------

    # Highlight the selected shop tab in green.
    trees_color = (34, 139, 34) if shop_tab == "trees" else (70, 70, 70)
    upgrades_color = (34, 139, 34) if shop_tab == "upgrades" else (70, 70, 70)

    pygame.draw.rect(screen, trees_color, trees_tab_rect)
    pygame.draw.rect(screen, upgrades_color, upgrades_tab_rect)

    # Render and center the tab labels.
    trees_text = shop_font.render("Trees", True, (255, 255, 255))
    upgrades_text = shop_font.render("Upgrades", True, (255, 255, 255))

    screen.blit(
        trees_text,
        trees_text.get_rect(center=trees_tab_rect.center)
    )
    screen.blit(
        upgrades_text,
        upgrades_text.get_rect(center=upgrades_tab_rect.center)
    )

    # Draw the tree using seasonal trunk and foliage colors.
    pygame.draw.rect(screen, palette["trunk"], tree_rect)
    pygame.draw.circle(screen, palette["foliage"], tree_center, tree_radius)

    # --------------------------------------------------
    # DRAW TREE SHOP
    # --------------------------------------------------

    # Only render the tree shop while its tab is selected.
    if shop_tab == "trees":

        # Restrict drawing to the scrollable shop viewport.
        screen.set_clip(shop_view_rect)

        for species, rect in shop_buttons.items():

            # Draw the purchase button.
            pygame.draw.rect(screen, (34, 139, 34), rect)

            # Retrieve the species' ownership, production, and current price.
            owned = count_trees(species)
            base_lps = PLANT_TYPES[species]["production_rate"]
            total_lps = get_species_production(species)
            price = game.shop.get_price(species)

            # Create the purchase label and species information.
            buy_text = shop_font.render(
                f"Buy - {price:,.0f} Leaves",
                True,
                (255, 255, 255)
            )

            name_text = shop_font.render(species, True, (0, 0, 0))
            owned_text = shop_font.render(
                f"Owned: {owned}", True, (0, 0, 0)
            )
            # Render the production of one tree and the combined production
            # of all owned trees of this species separately.
            each_text = shop_font.render(
                f"Each: {base_lps:,.0f} LPS",
                True,
                (0, 0, 0)
            )

            total_text = shop_font.render(
                f"Total: {total_lps:,.1f} LPS",
                True,
                (0, 0, 0)
            )


            # Position labels relative to their purchase button.
            # This keeps the information aligned while scrolling.
            screen.blit(name_text, (rect.x, rect.y - 60))
            screen.blit(owned_text, (rect.x, rect.y - 40))

            # Align individual production to the left and combined production
            # to the right, directly above the purchase button.
            screen.blit(each_text, (rect.x, rect.y - 20))

            total_rect = total_text.get_rect(
                topright=(rect.right, rect.y - 20)
            )
            screen.blit(total_text, total_rect)


            screen.blit(
                buy_text,
                buy_text.get_rect(center=rect.center)
            )

        # Restore drawing access to the entire screen.
        screen.set_clip(None)

# --------------------------------------------------
# DRAW UPGRADE SHOP
# --------------------------------------------------

    # Only render upgrades when the Upgrades tab is selected.
    if shop_tab == "upgrades":

        # Keep upgrade items inside the scrollable shop area.
        screen.set_clip(shop_view_rect)

        for upgrade, rect in upgrade_buttons.items():

            # Draw the upgrade purchase button.
            pygame.draw.rect(screen, (34, 139, 34), rect)

            # Retrieve upgrade information and ownership status.
            price = game.upgrades.get_price(upgrade)
            effect = UPGRADE_TYPES[upgrade]["effect"]

            # Check whether the player already owns this upgrade.
            owned = upgrade in game.upgrades.purchased_upgrades

            # Display "Owned" instead of a purchase price after buying.
            if owned:
                button_label = "Owned"
            else:
                button_label = f"Buy - {price:,.0f} Leaves"

            # Create the text displayed for each upgrade.
            name_text = shop_font.render(upgrade, True, (0, 0, 0))
            effect_text = shop_font.render(effect, True, (0, 0, 0))
            buy_text = shop_font.render(
                button_label, True, (255, 255, 255)
            )

            # Position the upgrade information above its button.
            screen.blit(name_text, (rect.x, rect.y - 60))
            screen.blit(effect_text, (rect.x, rect.y - 35))
            screen.blit(buy_text, buy_text.get_rect(center=rect.center))

        # Restore drawing access to the full game window.
        screen.set_clip(None)

    # --------------------------------------------------
    # DRAW PLAYER STATISTICS
    # --------------------------------------------------

    # Display the leaf balance and elapsed time without long decimals.
    balance_text = font.render(
        f"Leaves: {game.economy.balance:,.0f}",
        True,
        (0, 0, 0)
    )

    time_text = font.render(
        f"Elapsed time: {int(game.elapsed_time)}s",
        True,
        (0, 0, 0)
    )

    screen.blit(time_text, (20, 60))
    screen.blit(balance_text, (20, 20))

    # Retrieve the current season's production multiplier for the HUD.
    current_multiplier = game.season_multipliers[current_season]

    # Include purchased upgrade bonuses in the displayed production rate.
    current_lps = (
        game.garden.total_production(1)
        * current_multiplier
        * game.upgrades.get_production_multiplier()
    )
    # Display total trees and seasonal leaf production per second.
    total_trees_text = font.render(
        f"Total trees: {len(game.garden.plants)}",
        True,
        (0, 0, 0)
    )

    production_rate_text = font.render(
        f"Production: {current_lps:,.1f} LPS",
        True,
        (0, 0, 0)
    )

    # Align the statistics to the right side of the window.
    total_trees_rect = total_trees_text.get_rect(topright=(780, 20))
    production_rate_rect = production_rate_text.get_rect(topright=(780, 60))

    screen.blit(total_trees_text, total_trees_rect)
    screen.blit(production_rate_text, production_rate_rect)

    # --------------------------------------------------
    # DRAW SEASON INFORMATION
    # --------------------------------------------------

    # Calculate the time remaining before the next season begins.
    remaining_time = game.season_duration - (
        game.elapsed_time % game.season_duration
    )

    # Display the season name, production multiplier, and countdown.
    season_text = font.render(
        f"{current_season} ({current_multiplier}x) | {remaining_time:.0f}s remaining",
        True,
        (0, 0, 0)
    )

    screen.blit(season_text, (60, 500))

    # Update the display with everything drawn during this frame.
    pygame.display.flip()


# Shut down Pygame after exiting the main loop.
pygame.quit()
