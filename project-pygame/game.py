"""
Star Dodger - My Buildathon 2 Project (Pygame)

Run (terminal inside the project-pygame folder):
    python game.py

Game states:
    "start" -> SPACE -> "playing" -> (0 lives) -> "game_over" -> SPACE -> "playing"
"""

import random
import pygame

# ---------- Setup ----------
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Star Dodger")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)
big_font = pygame.font.SysFont(None, 80)

# Colours (R, G, B)
BG = (20, 22, 34)
WHITE = (255, 255, 255)
PLAYER_COLOR = (80, 200, 255)
GOLD = (255, 210, 0)
ENEMY_COLOR = (255, 80, 80)

PLAYER_SPEED = 7


def spawn_falling_object(size, speed_min, speed_max):
    """Create a dictionary holding a Rect and a vertical fall speed."""
    rect = pygame.Rect(random.randint(0, WIDTH - size), random.randint(-HEIGHT, -size), size, size)
    speed = random.randint(speed_min, speed_max)
    return {"rect": rect, "speed": speed}


def reset_game():
    """Set every game variable back to its starting value (start and restart)."""
    global player, score, lives, coins, enemies
    player = pygame.Rect(WIDTH // 2 - 25, HEIGHT - 80, 50, 50)
    score = 0
    lives = 3
    coins = [spawn_falling_object(25, 3, 6) for _ in range(5)]
    enemies = [spawn_falling_object(35, 4, 8) for _ in range(4)]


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
        if keys[pygame.K_UP]:
            player.y -= PLAYER_SPEED
        if keys[pygame.K_DOWN]:
            player.y += PLAYER_SPEED
        player.clamp_ip(screen.get_rect())  # stay inside the window

        # Move coins and check collection
        for coin in coins:
            coin["rect"].y += coin["speed"]
            if coin["rect"].top > HEIGHT:
                coin["rect"].topleft = (random.randint(0, WIDTH - 25), random.randint(-150, -25))
            elif player.colliderect(coin["rect"]):
                score += 10
                coin["rect"].topleft = (random.randint(0, WIDTH - 25), random.randint(-150, -25))

        # Move enemies and check hits
        for enemy in enemies:
            enemy["rect"].y += enemy["speed"]
            if enemy["rect"].top > HEIGHT:
                enemy["rect"].topleft = (random.randint(0, WIDTH - 35), random.randint(-200, -35))
            elif player.colliderect(enemy["rect"]):
                lives -= 1
                enemy["rect"].topleft = (random.randint(0, WIDTH - 35), random.randint(-200, -35))

        # Game-over rule
        if lives <= 0:
            state = "game_over"

    # ===== 3. DRAW =====
    screen.fill(BG)

    if state == "start":
        draw_text("STAR DODGER", big_font, GOLD, 210)
        draw_text("Arrow keys to move | Catch gold stars, dodge red blocks", font, WHITE, 300)
        draw_text("Press SPACE to start", font, WHITE, 360)

    elif state == "playing":
        pygame.draw.rect(screen, PLAYER_COLOR, player, border_radius=8)

        for coin in coins:
            pygame.draw.ellipse(screen, GOLD, coin["rect"])

        for enemy in enemies:
            pygame.draw.rect(screen, ENEMY_COLOR, enemy["rect"], border_radius=6)

        screen.blit(font.render(f"Score: {score}", True, WHITE), (15, 15))
        screen.blit(font.render(f"Lives: {lives}", True, ENEMY_COLOR), (WIDTH - 120, 15))

    else:  # game_over
        draw_text("GAME OVER", big_font, ENEMY_COLOR, 230)
        draw_text(f"Final Score: {score}", font, WHITE, 320)
        draw_text("Press SPACE to play again", font, WHITE, 370)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
