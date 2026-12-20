import pygame

pygame.init()

# Create game window
window = pygame.display.set_mode((600, 700))
pygame.display.set_caption("Game Development")

# Load icon
icon = pygame.image.load("icon.png")
pygame.display.set_icon(icon)

# Load spaceship
spaceship = pygame.image.load("icon.png")

# Initial spaceship position
spaceship_x = 200
spaceship_y = 300

# Load background
bg = pygame.image.load("Background.jpg")


# Display spaceship
def display_spaceship(x, y):
    window.blit(spaceship, (x, y))


# Main method
def main():
    global spaceship_x, spaceship_y

    game_on = True

    while game_on:

        # Display background
        window.blit(bg, (0, 0))

        # Check events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_on = False

        # Keyboard controls
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            spaceship_x -= 1

        if keys[pygame.K_RIGHT]:
            spaceship_x += 1

        if keys[pygame.K_UP]:
            spaceship_y -= 1

        if keys[pygame.K_DOWN]:
            spaceship_y += 1

        # Display spaceship
        display_spaceship(spaceship_x, spaceship_y)

        pygame.display.update()

    pygame.quit()


# Call main method
if __name__ == "__main__":
    main()
