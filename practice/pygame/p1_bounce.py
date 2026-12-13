"""
🟢 EASY · Exercise P1: Bouncing ball
Task: a ball moves diagonally and BOUNCES off all 4 walls.

1. TYPE the code from 03-PRACTICE.md, Exercise P1, below this box (replace the line that says so).
2. Run it (terminal in the practice/pygame folder):
       python p1_bounce.py
   Close the window to stop.
3. "Your turn": make the change from the guide, so this file shows YOUR work.
4. Push your practice (see the end of 03-PRACTICE.md).
"""
import pygame

# Type the rest of the code from the guide here.
pygame.init()
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

ball = pygame.Rect(100, 100, 80, 80)
dx, dy = 9, 8

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    ball.x += dx
    ball.y += dy

    if ball.left <= 0 or ball.right >= WIDTH:
        dx = -dx
    if ball.top <= 0 or ball.bottom >= HEIGHT:
        dy = -dy

    screen.fill((30, 30, 46))
    pygame.draw.ellipse(screen, (0, 220, 255), ball)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
