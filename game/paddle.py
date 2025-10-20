import pygame

class Paddle:
    def __init__(self, x, y, width, height, speed=7):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.speed = speed

    def move(self, dy, screen_height):
        self.y += dy
        self.y = max(0, min(self.y, screen_height - self.height))

    def rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)

    def auto_track(self, ball, screen_height, difficulty=0.6):
        """AI paddle tracking with difficulty factor (0-1)."""
        target_y = ball.y + ball.height / 2 - self.height / 2
        delta = target_y - self.y

        move_amount = self.speed * difficulty
        if abs(delta) < move_amount:
            move_amount = abs(delta)

        if delta < 0:
            self.move(-move_amount, screen_height)
        elif delta > 0:
            self.move(move_amount, screen_height)
