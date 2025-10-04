import pygame

# Initialize Pygame
pygame.init()

# Define colors
WHITE = pygame.Color('white')
RED = pygame.Color('red')
BLUE = pygame.Color('blue')
BLACK = pygame.Color('black')

# Screen dimensions
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 400

# Sprite class
class RectangleSprite(pygame.sprite.Sprite):
    def __init__(self, color, width, height, x, y):
        super().__init__()

        # Create a rectangular surface and fill with color
        self.image = pygame.Surface([width, height])
        self.image.fill(color)

        # Get the rectangle object for positioning
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    # Move sprite by offset
    def move(self, dx=0, dy=0):
        self.rect.x += dx
        self.rect.y += dy

        # Keep sprite inside screen boundaries
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > SCREEN_HEIGHT:
            self.rect.bottom = SCREEN_HEIGHT


# Create the game window
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Two Rectangular Sprites")

# Create two sprites
player = RectangleSprite(RED, 40, 30, 100, 100)
enemy = RectangleSprite(BLUE, 60, 40, 300, 200)

# Add sprites to a group
all_sprites = pygame.sprite.Group()
all_sprites.add(player)
all_sprites.add(enemy)

# Game loop control
running = True
clock = pygame.time.Clock()

# Main game loop
while running:
    for event in pygame.event.get():
        # Exit when the window is closed
        if event.type == pygame.QUIT:
            running = False

    # Get keys pressed
    keys = pygame.key.get_pressed()

    # Control player with arrow keys
    if keys[pygame.K_LEFT]:
        player.move(dx=-3)
    if keys[pygame.K_RIGHT]:
        player.move(dx=3)
    if keys[pygame.K_UP]:
        player.move(dy=-3)
    if keys[pygame.K_DOWN]:
        player.move(dy=3)

    # Fill the background
    screen.fill(BLACK)

    # Draw all sprites
    all_sprites.draw(screen)

    # Refresh the screen
    pygame.display.flip()

    # Limit FPS
    clock.tick(60)

# Quit Pygame
pygame.quit()
