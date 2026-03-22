import pygame

from circleshape import CircleShape
from constants import BULLET_RADIUS, SCREEN_HEIGHT, SCREEN_WIDTH


class Shot(CircleShape):
    def __init__(self, x, y, radius=BULLET_RADIUS, color=(255, 0, 0)):
        super().__init__(x, y, radius)
        self.color = color
        self.damage = 1
        self.lifetime = 3.0

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, self.position, self.radius)
        if self.radius > 3:
            glow_color = (
                min(255, self.color[0] + 50),
                min(255, self.color[1] + 50),
                min(255, self.color[2] + 50),
            )
            pygame.draw.circle(screen, glow_color, self.position, self.radius * 0.5)

    def update(self, dt):
        self.position += self.velocity * dt
        self.lifetime -= dt

        if self.lifetime <= 0:
            self.kill()
            return

        if self.position.x < -self.radius:
            self.position.x = SCREEN_WIDTH + self.radius
        elif self.position.x > SCREEN_WIDTH + self.radius:
            self.position.x = -self.radius
        if self.position.y < -self.radius:
            self.position.y = SCREEN_HEIGHT + self.radius
        elif self.position.y > SCREEN_HEIGHT + self.radius:
            self.position.y = -self.radius


class SpreadShot(Shot):
    def __init__(self, x, y):
        super().__init__(x, y, BULLET_RADIUS * 0.7, (255, 165, 0))
        self.damage = 0.5


class LaserShot(Shot):
    def __init__(self, x, y, rotation):
        super().__init__(x, y, BULLET_RADIUS * 0.5, (0, 255, 0))
        self.rotation = rotation
        self.length = 30
        self.damage = 2

    def draw(self, screen):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        end_pos = self.position + forward * self.length
        pygame.draw.line(screen, self.color, self.position, end_pos, 3)
        pygame.draw.line(screen, (150, 255, 150), self.position, end_pos, 1)


class PlasmaShot(Shot):
    def __init__(self, x, y):
        super().__init__(x, y, BULLET_RADIUS * 2, (138, 43, 226))
        self.damage = 3
        self.pulse_timer = 0

    def draw(self, screen):
        import math

        pulse = abs(math.sin(self.pulse_timer * 5)) * 3
        pygame.draw.circle(screen, self.color, self.position, self.radius + pulse)
        inner_color = (200, 100, 255)
        pygame.draw.circle(screen, inner_color, self.position, self.radius * 0.5)

    def update(self, dt):
        super().update(dt)
        self.pulse_timer += dt
