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
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                leaves_collected = game.advance_time(1)
                print(f"You collected {leaves_collected} leaves.")
            elif event.key == pygame.K_m:
                if game.buy_plant("Maple"):
                    print("You purchased: Maple sapling.")
                else:
                    print("Not enough leaves!")

    screen.fill((255, 255, 255))  # Fill the screen with white color
    balance_text = font.render(f"Leaves: {game.economy.balance}", True, (0, 0, 0))
    time_text = font.render(f"Elapsed time: {game.elapsed_time}", True, (0, 0, 0))
    screen.blit(time_text, (20, 60))
    screen.blit(balance_text, (20, 20))
    pygame.display.flip()  # Update the display
    clock.tick(60)  # Limit the frame rate to 60 FPS
pygame.quit()