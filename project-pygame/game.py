"""
Catch the Falling Fruits - My Buildathon 2 project (Pygame)

Run (terminal inside the project-pygame folder):
    python game.py

Game states:  "start"  ->  SPACE  ->  "playing"  ->  (lives == 0)  ->  "game_over"  ->  SPACE  ->  "playing"
"""
import random
import pygame

# ---------- Setup ----------
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Falling Fruits")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)
big_font = pygame.font.SysFont(None, 72)

# Colours (R, G, B)
BG = (20, 24, 40)
WHITE = (255, 255, 255)
BASKET_COLOR = (80, 200, 255)
GOLD = (255, 210, 0)
FRUIT_COLORS = [(255, 80, 80), (255, 180, 0), (100, 230, 100), (220, 100, 255)]

PLAYER_SPEED = 9


def reset_game():
    """Set every game variable back to its starting value (start and restart)."""
    global player, score, lives, fruit, fruit_color, fruit_speed
    player = pygame.Rect(WIDTH // 2 - 50, HEIGHT - 60, 100, 25)
    score = 0
    lives = 3
    fruit_speed = 5
    fruit = pygame.Rect(random.randint(20, WIDTH - 50), 0, 30, 30)
    fruit_color = random.choice(FRUIT_COLORS)


def draw_text(text, the_font, color, center_y):
    """Draw text centred horizontally at height center_y."""
    surface = the_font.render(text, True, color)
    screen.blit(surface, surface.get_rect(center=(WIDTH // 2, center_y)))


reset_game()
state = "start"
running = True

# ---------- Game loop ----------
while running:
    # ===== 1. EVENTS =====
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if state in ("start", "game_over"):
                reset_game()
                state = "playing"

    # ===== 2. UPDATE =====
    if state == "playing":
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player.x -= PLAYER_SPEED
        if keys[pygame.K_RIGHT]:
            player.x += PLAYER_SPEED
        player.clamp_ip(screen.get_rect())

        # Move the falling fruit down
        fruit.y += fruit_speed

        # Check if basket catches the fruit
        if player.colliderect(fruit):
            score += 1
            fruit_speed += 0.3
            fruit.topleft = (random.randint(20, WIDTH - 50), 0)
            fruit_color = random.choice(FRUIT_COLORS)

        # Check if fruit falls past the bottom
        elif fruit.top > HEIGHT:
            lives -= 1
            fruit.topleft = (random.randint(20, WIDTH - 50), 0)
            fruit_color = random.choice(FRUIT_COLORS)
            if lives == 0:
                state = "game_over"

    # ===== 3. DRAW =====
    screen.fill(BG)

    if state == "start":
        draw_text("CATCH THE FALLING FRUITS", big_font, GOLD, 220)
        draw_text("Use LEFT and RIGHT arrow keys to move the basket", font, WHITE, 310)
        draw_text("Press SPACE to start", font, WHITE, 360)

    elif state == "playing":
        pygame.draw.rect(screen, BASKET_COLOR, player, border_radius=10)
        pygame.draw.ellipse(screen, fruit_color, fruit)
        screen.blit(font.render(f"Score: {score}", True, WHITE), (15, 15))
        screen.blit(font.render(f"Lives: {lives}", True, (255, 100, 100)), (WIDTH - 120, 15))

    else:  # game_over
        draw_text("GAME OVER", big_font, (255, 90, 90), 220)
        draw_text(f"Final Score: {score}", font, GOLD, 300)
        draw_text("Press SPACE to play again", font, WHITE, 360)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
