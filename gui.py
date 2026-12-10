import pygame
from game import Game
from shop import Shop
from garden import Garden
from economy import Economy
from plant_types import PLANT_TYPES

economy = Economy(10) # Creating an Economy instance with an initial balance of 10 leaves
shop = Shop(economy) # Creating a Shop instance with the economy
garden = Garden() # Creating a Garden instance

game = Game(economy, shop, garden)

def count_trees(species):
    return sum(1 for plant in game.garden.plants if plant.species == species)

def get_species_production(species):
    return sum(
        plant.produce(1)
        for plant in game.garden.plants
        if plant.species == species
    )


pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Leafy Loot V2")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)
shop_font = pygame.font.Font(None, 26)
time_accumulator = 0.0

buy_maple_rect = pygame.Rect(575, 225, 200, 50)
buy_oak_rect = pygame.Rect(575, 430, 200, 50)

garden_rect = pygame.Rect(50, 100, 450, 400)  # Garden area rectangle
sidebar_rect = pygame.Rect(550, 0, 250, 600)

tree_rect = pygame.Rect(0, 0, 20, 100)  # Tree trunk rectangled
tree_radius = 60  # Radius of the tree foliage
tree_center = garden_rect.center  # Center of the tree foliage
tree_rect.midtop = tree_center

current_season = game.get_current_season()
remaining_time = game.season_duration - (game.elapsed_time % game.season_duration)

running = True
while running:
    # Handle events and update game state
    delta_time = clock.tick(60) / 1000.0  # Time in seconds since last frame
    time_accumulator += delta_time

    while time_accumulator >= 1.0:
        game.advance_time(1)  # Advance game time by 1 second
        time_accumulator -= 1.0

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                leaves_collected = game.shake_tree()
                print(f"You collected {leaves_collected} leaves.")
            elif event.key == pygame.K_b:
                if game.buy_plant("Maple"):
                    print("You purchased: Maple sapling.")
                else:
                    print("Not enough leaves!")
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # Left mouse button
                if buy_maple_rect.collidepoint(event.pos):
                    if game.buy_plant("Maple"):
                        print("You purchased: Maple sapling.")
                    else:
                        print("Not enough leaves!")
                elif buy_oak_rect.collidepoint(event.pos):
                    if game.buy_plant("Oak"):
                        print("You purchased: Oak sapling.")
                    else:
                        print("Not enough leaves!")
                elif tree_rect.collidepoint(event.pos) or (pygame.Vector2(event.pos) - pygame.Vector2(tree_center)).length() <= tree_radius:
                    leaves_collected = game.shake_tree()
                    print(f"Tree shaken! +{leaves_collected}")

    screen.fill((255, 255, 255))  # Fill the screen with white color

    pygame.draw.rect(screen, (150, 205, 100), garden_rect)  # Draw the garden area
    pygame.draw.rect(screen, (230, 225, 210), sidebar_rect)
    pygame.draw.rect(screen, (139, 90, 43), tree_rect)    # Draw the tree trunk
    pygame.draw.circle(screen, (34, 139, 34), tree_center, tree_radius)   # Draw the tree foliage
    pygame.draw.rect(screen, (34, 139, 34), buy_maple_rect)  # Buy button rectangle
    pygame.draw.rect(screen, (34, 139, 34), buy_oak_rect)  # Buy button rectangle

    buy_text = font.render(f"Buy Maple - {game.shop.get_price('Maple')}", True, (255, 255, 255))
    text_rect = buy_text.get_rect(center=buy_maple_rect.center)

    screen.blit(buy_text, text_rect)
    buy_oak_text = font.render(f"Buy Oak - {game.shop.get_price('Oak')}", True, (255, 255, 255))

    text_oak_rect = buy_oak_text.get_rect(center=buy_oak_rect.center)
    screen.blit(buy_oak_text, text_oak_rect)

    balance_text = font.render(f"Leaves: {game.economy.balance}", True, (0, 0, 0))
    time_text = font.render(f"Elapsed time: {game.elapsed_time}", True, (0, 0, 0))
    screen.blit(time_text, (20, 60))
    screen.blit(balance_text, (20, 20))

    current_season = game.get_current_season()
    current_multiplier = game.season_multipliers[current_season]

    current_lps = game.garden.total_production(1) * current_multiplier

    total_trees_text = font.render(
    f"Total trees: {len(game.garden.plants)}", True, (0, 0, 0)
    )
    production_rate_text = font.render(
    f"Production: {game.garden.total_production(1)} LPS", True, (0, 0, 0)
    )

    maple_count = count_trees("Maple")
    oak_count = count_trees("Oak")
    maple_production = get_species_production("Maple")
    oak_production = get_species_production("Oak")
    maple_base = PLANT_TYPES["Maple"]["production_rate"]
    oak_base = PLANT_TYPES["Oak"]["production_rate"]

    maple_count_text = shop_font.render(f"Owned: {maple_count}", True, (0, 0, 0))
    oak_count_text = shop_font.render(f"Owned: {oak_count}", True, (0, 0, 0))
    maple_production_text = shop_font.render(
    f"Total: {maple_production} LPS", True, (0, 0, 0)
    )
    oak_production_text = shop_font.render(
        f"Total: {oak_production} LPS", True, (0, 0, 0)
    )
    maple_base_text = shop_font.render(
    f"Each: {maple_base} LPS", True, (0, 0, 0)
    )

    oak_base_text = shop_font.render(
    f"Each: {oak_base} LPS", True, (0, 0, 0)
    )

    # Maple information
    screen.blit(maple_count_text, (575, 120))
    screen.blit(maple_base_text, (575, 150))
    screen.blit(maple_production_text, (575, 180))

    # Oak information
    screen.blit(oak_count_text, (575, 325))
    screen.blit(oak_base_text, (575, 355))
    screen.blit(oak_production_text, (575, 385))

    total_trees_rect = total_trees_text.get_rect(topright=(780, 20))
    production_rate_rect = production_rate_text.get_rect(topright=(780, 60))

    screen.blit(total_trees_text, total_trees_rect)
    screen.blit(production_rate_text, production_rate_rect)

    remaining_time = game.season_duration - (game.elapsed_time % game.season_duration)

    season_text = font.render(
    f"{current_season} ({current_multiplier}x) | {remaining_time:.0f}s remaining",
    True,
    (0, 0, 0)
    )
    screen.blit(season_text, (60, 500))
    pygame.display.flip()  # Update the display
pygame.quit()