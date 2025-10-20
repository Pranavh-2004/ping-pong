import pygame
import random

class Ball:
    def __init__(self, x, y, width, height, screen_width, screen_height):
        self.original_x = x
        self.original_y = y
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.velocity_x = random.choice([-5, 5])
        self.velocity_y = random.choice([-3, 3])

    def rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)

    def move(self):
        """Move the ball and bounce off top/bottom walls."""
        self.x += self.velocity_x
        self.y += self.velocity_y

        # Bounce off top/bottom
        if self.y <= 0:
            self.y = 0
            self.velocity_y *= -1
            return "wall_bounce"
        elif self.y + self.height >= self.screen_height:
            self.y = self.screen_height - self.height
            self.velocity_y *= -1
            return "wall_bounce"
        return None

    def check_collision(self, player, ai):
        ball_rect = self.rect()
        next_rect = ball_rect.move(self.velocity_x, self.velocity_y)

        player_rect = player.rect()
        ai_rect = ai.rect()

        # Player paddle collision
        if player_rect.colliderect(ball_rect) or player_rect.colliderect(next_rect):
            self.x = player_rect.right
            self.velocity_x = abs(self.velocity_x)
            offset = (self.y + self.height / 2) - (player_rect.y + player_rect.height / 2)
            self.velocity_y += offset * 0.05
            return "paddle_hit"

        # AI paddle collision
        if ai_rect.colliderect(ball_rect) or ai_rect.colliderect(next_rect):
            self.x = ai_rect.left - self.width
            self.velocity_x = -abs(self.velocity_x)
            offset = (self.y + self.height / 2) - (ai_rect.y + ai_rect.height / 2)
            self.velocity_y += offset * 0.05
            return "paddle_hit"

        return None

    def reset(self):
        self.x = self.original_x
        self.y = self.original_y
        self.velocity_x = random.choice([-5, 5])
        self.velocity_y = random.choice([-3, 3])
