import pygame
from game.game_engine import GameEngine

# Initialize Pygame
pygame.init()

# Screen
WIDTH, HEIGHT = 800, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ping Pong - Pygame Version")

# Clock
clock = pygame.time.Clock()
FPS = 60

# Sounds
try:
    paddle_hit_sound = pygame.mixer.Sound("assets/paddle_hit.wav")
    wall_bounce_sound = pygame.mixer.Sound("assets/wall_bounce.wav")
    score_sound = pygame.mixer.Sound("assets/score.wav")
except Exception:
    paddle_hit_sound = wall_bounce_sound = score_sound = None

# Engine
engine = GameEngine(WIDTH, HEIGHT, win_score=5,
                    sounds=(paddle_hit_sound, wall_bounce_sound, score_sound))

# Main loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        engine.handle_event(event)

    engine.handle_input()
    engine.update()
    engine.render(SCREEN)

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
