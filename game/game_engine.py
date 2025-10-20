import pygame
from .paddle import Paddle
from .ball import Ball

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

class GameEngine:
    def __init__(self, width, height, win_score=5, sounds=None):
        self.width = width
        self.height = height
        self.paddle_width = 10
        self.paddle_height = 100
        self.winning_score = win_score

        # Sounds tuple: (paddle_hit, wall_bounce, score)
        self.hit_sound, self.wall_sound, self.score_sound = sounds or (None, None, None)

        # Entities
        self.player = Paddle(10, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ai = Paddle(width - 20, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ball = Ball(width // 2, height // 2, 7, 7, width, height)

        # State
        self.player_score = 0
        self.ai_score = 0
        self.state = "MENU"  # MENU | PLAYING | GAME_OVER
        self.winner = None

        # Fonts
        self.font = pygame.font.SysFont("Arial", 30)
        self.big_font = pygame.font.SysFont("Arial", 60)

    # ------------------- INPUT -------------------
    def handle_input(self):
        if self.state != "PLAYING":
            return
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.player.move(-10, self.height)
        if keys[pygame.K_s]:
            self.player.move(10, self.height)

    # ------------------- UPDATE -------------------
    def update(self):
        if self.state != "PLAYING":
            return None

        event_result = self.ball.move()
        collision = self.ball.check_collision(self.player, self.ai)
        if collision == "paddle_hit":
            event_result = "paddle_hit"

        # Scoring
        if self.ball.x <= 0:
            self.ai_score += 1
            self.ball.reset()
            event_result = "score"
        elif self.ball.x + self.ball.width >= self.width:
            self.player_score += 1
            self.ball.reset()
            event_result = "score"

        # AI movement
        self.ai.auto_track(self.ball, self.height)

        # Game Over
        if self.player_score >= self.winning_score:
            self.state = "GAME_OVER"
            self.winner = "Player"
        elif self.ai_score >= self.winning_score:
            self.state = "GAME_OVER"
            self.winner = "AI"

        # Play sounds
        if event_result == "paddle_hit" and self.hit_sound:
            self.hit_sound.play()
        elif event_result == "wall_bounce" and self.wall_sound:
            self.wall_sound.play()
        elif event_result == "score" and self.score_sound:
            self.score_sound.play()

        return event_result

    # ------------------- RENDER -------------------
    def render(self, screen):
        screen.fill(BLACK)
        if self.state == "MENU":
            self.render_menu(screen)
        elif self.state == "GAME_OVER":
            self.render_game_over(screen)
        else:
            pygame.draw.rect(screen, WHITE, self.player.rect())
            pygame.draw.rect(screen, WHITE, self.ai.rect())
            pygame.draw.ellipse(screen, WHITE, self.ball.rect())
            pygame.draw.aaline(screen, WHITE, (self.width // 2, 0), (self.width // 2, self.height))

            # Scores
            player_text = self.font.render(str(self.player_score), True, WHITE)
            ai_text = self.font.render(str(self.ai_score), True, WHITE)
            screen.blit(player_text, (self.width // 4, 20))
            screen.blit(ai_text, (self.width * 3 // 4, 20))

    # ------------------- MENU & GAME OVER -------------------
    def render_menu(self, screen):
        title = self.big_font.render("Ping Pong", True, WHITE)
        screen.blit(title, (self.width // 2 - title.get_width() // 2, self.height // 3))
        instructions = [
            "Press 3 for Best of 3",
            "Press 5 for Best of 5",
            "Press 7 for Best of 7",
            "Press ESC to Quit",
        ]
        for i, text in enumerate(instructions):
            msg = self.font.render(text, True, WHITE)
            screen.blit(msg, (self.width // 2 - msg.get_width() // 2, self.height // 2 + i * 40))

    def render_game_over(self, screen):
        text = self.big_font.render(f"{self.winner} Wins!", True, WHITE)
        subtext = self.font.render("Press R to Replay or ESC to Quit", True, WHITE)
        screen.blit(text, (self.width // 2 - text.get_width() // 2, self.height // 2 - 50))
        screen.blit(subtext, (self.width // 2 - subtext.get_width() // 2, self.height // 2 + 30))

    # ------------------- EVENT HANDLING -------------------
    def handle_event(self, event):
        if event.type != pygame.KEYDOWN:
            return
        if self.state == "MENU":
            if event.key == pygame.K_3:
                self.start_game(3)
            elif event.key == pygame.K_5:
                self.start_game(5)
            elif event.key == pygame.K_7:
                self.start_game(7)
            elif event.key == pygame.K_ESCAPE:
                pygame.quit()
                exit()
        elif self.state == "GAME_OVER":
            if event.key == pygame.K_r:
                self.state = "MENU"
            elif event.key == pygame.K_ESCAPE:
                pygame.quit()
                exit()

    # ------------------- STATE MANAGEMENT -------------------
    def start_game(self, best_of):
        self.winning_score = (best_of // 2) + 1
        self.player_score = 0
        self.ai_score = 0
        self.winner = None
        self.ball.reset()
        self.state = "PLAYING"
