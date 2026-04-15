import pygame

# Initialize Pygame
pygame.init()

# Set up the display
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Basic Movement with Pygame')

# Define colors
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)

# Player settings
player_pos = [WIDTH // 2, HEIGHT // 2]
player_size = 50
player_speed = 5

# Main game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        player_pos[0] -= player_speed
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        player_pos[0] += player_speed
    if keys[pygame.K_UP] or keys[pygame.K_w]:
        player_pos[1] -= player_speed
    if keys[pygame.K_DOWN] or keys[pygame.K_s]:
        player_pos[1] += player_speed

    # Collision detection with screen boundaries
    player_pos[0] = max(0, min(player_pos[0], WIDTH - player_size))
    player_pos[1] = max(0, min(player_pos[1], HEIGHT - player_size))

    # Fill the screen with white color
    screen.fill(WHITE)

    # Draw the player (a blue square)
    pygame.draw.rect(screen, BLUE, (player_pos[0], player_pos[1], player_size, player_size))

    # Update the display
    pygame.display.flip()

# Quit Pygame
pygame.quit()