import pygame
from game import Game
from shop import Shop
from garden import Garden
from economy import Economy

economy = Economy(10) # Creating an Economy instance with an initial balance of 10 leaves
shop = Shop(economy) # Creating a Shop instance with the economy
garden = Garden() # Creating a Garden instance

game = Game(economy, shop, garden)

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Leafy Loot V2")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)
time_accumulator = 0.0

tree_rect = pygame.Rect(390, 300, 20, 100)  # Tree trunk rectangle
tree_center = (400, 300)  # Center of the tree foliage
tree_radius = 60  # Radius of the tree foliage
buy_maple_rect = pygame.Rect(500, 500, 200, 50)
buy_oak_rect = pygame.Rect(270, 500, 200, 50)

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

    pygame.draw.rect(screen, (150, 205, 100), (50, 100, 700, 400))  # Draw the garden area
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

    total_trees_text = font.render(
    f"Total trees: {len(game.garden.plants)}", True, (0, 0, 0)
    )
    production_rate_text = font.render(
    f"Production: {game.garden.total_production(1)} LPS", True, (0, 0, 0)
    )
    total_trees_rect = total_trees_text.get_rect(topright=(780, 20))
    production_rate_rect = production_rate_text.get_rect(topright=(780, 60))

    screen.blit(total_trees_text, total_trees_rect)
    screen.blit(production_rate_text, production_rate_rect)
    pygame.display.flip()  # Update the display
pygame.quit()