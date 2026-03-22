import math
import random

import pygame

from circleshape import CircleShape
from constants import SCREEN_HEIGHT, SCREEN_WIDTH

POWERUP_RADIUS = 15
POWERUP_SPEED = 50
POWERUP_DURATION = 5.0
POWERUP_SPAWN_CHANCE = 0.3


class PowerUp(CircleShape):
    def __init__(self, x, y, powerup_type):
        super().__init__(x, y, POWERUP_RADIUS)
        self.powerup_type = powerup_type
        self.velocity = (
            pygame.Vector2(random.uniform(-1, 1), random.uniform(-1, 1)).normalize()
            * POWERUP_SPEED
        )
        self.lifetime = 10.0
        self.pulse_timer = 0

    def update(self, dt):
        self.position += self.velocity * dt
        self.lifetime -= dt
        self.pulse_timer += dt

        if self.position.x < -self.radius:
            self.position.x = SCREEN_WIDTH + self.radius
        elif self.position.x > SCREEN_WIDTH + self.radius:
            self.position.x = -self.radius
        if self.position.y < -self.radius:
            self.position.y = SCREEN_HEIGHT + self.radius
        elif self.position.y > SCREEN_HEIGHT + self.radius:
            self.position.y = -self.radius

        if self.lifetime <= 0:
            self.kill()

    def draw(self, screen):
        pulse = abs(math.sin(self.pulse_timer * 4)) * 0.3 + 0.7
        radius = int(self.radius * pulse)

        if self.powerup_type == "shield":
            pygame.draw.circle(screen, (0, 100, 255), self.position, radius, 2)
            pygame.draw.circle(screen, (0, 150, 255), self.position, radius - 4, 1)
            font = pygame.font.Font(None, 20)
            text = font.render("S", True, (100, 200, 255))
            text_rect = text.get_rect(center=self.position)
            screen.blit(text, text_rect)
        elif self.powerup_type == "speed":
            pygame.draw.circle(screen, (255, 200, 0), self.position, radius, 2)
            forward = pygame.Vector2(0, -1) * (radius - 4)
            left = pygame.Vector2(-5, 5)
            right = pygame.Vector2(5, 5)
            pygame.draw.polygon(
                screen,
                (255, 255, 0),
                [self.position + forward, self.position + left, self.position + right],
            )

    def apply(self, player):
        if self.powerup_type == "shield":
            player.activate_shield(POWERUP_DURATION)
        elif self.powerup_type == "speed":
            player.activate_speed_boost(POWERUP_DURATION)
        self.kill()


class ShieldPowerUp(PowerUp):
    def __init__(self, x, y):
        super().__init__(x, y, "shield")


class SpeedPowerUp(PowerUp):
    def __init__(self, x, y):
        super().__init__(x, y, "speed")


def spawn_random_powerup(x, y):
    if random.random() < POWERUP_SPAWN_CHANCE:
        powerup_type = random.choice(["shield", "speed"])
        if powerup_type == "shield":
            return ShieldPowerUp(x, y)
        else:
            return SpeedPowerUp(x, y)
    return None
