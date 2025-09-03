import pygame
import random

# Initialize pygame
pygame.init()

# Screen dimensions and setup
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Adventure Game")

# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

# Load sounds
monster_attack_sound = pygame.mixer.Sound("monsterattack.mp3")
level_up_sound = pygame.mixer.Sound("level_up.wav")

# Font for rendering text
font = pygame.font.Font(None, 36)

# Player stats
CURRENT_HEALTH, NUM_COINS, level = 20, 0, 1
level_thresholds = {2: 20, 3: 40}

# Function to draw text
def draw_text(text, x, y, color=BLACK):
    text_surface = font.render(text, True, color)
    screen.blit(text_surface, (x, y))

# Main game loop
running = True
while running:
    screen.fill(WHITE)  # Clear screen with white background
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Game logic example
    if random.choice([True, False]):  # Randomly encounter a monster
        monster_attack_sound.play()
        CURRENT_HEALTH -= 5
        screen.fill(RED)
        pygame.display.flip()
        pygame.time.delay(500)

    # Level up example
    if NUM_COINS >= level_thresholds.get(level, float('inf')):
        level += 1
        level_up_sound.play()
        pygame.time.delay(500)

    # Display stats
    draw_text(f"Health: {CURRENT_HEALTH}", 10, 10)
    draw_text(f"Coins: {NUM_COINS}", 10, 50)
    draw_text(f"Level: {level}", 10, 90)
    pygame.display.flip()

    pygame.time.delay(1000)  # Game speed control

pygame.quit()
