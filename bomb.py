import math

import pygame

from circleshape import CircleShape
from constants import BOMB_EXPLOSION_RADIUS, BOMB_FUSE_TIME, BOMB_RADIUS


class Bomb(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, BOMB_RADIUS)
        self.fuse_timer = BOMB_FUSE_TIME
        self.exploding = False
        self.explosion_timer = 0.3
        self.explosion_radius = 0
        self.max_explosion_radius = BOMB_EXPLOSION_RADIUS

    def draw(self, screen):
        if self.exploding:
            pygame.draw.circle(
                screen, (255, 200, 50), self.position, int(self.explosion_radius), 3
            )
            pygame.draw.circle(
                screen,
                (255, 100, 0),
                self.position,
                int(self.explosion_radius * 0.7),
                2,
            )
            pygame.draw.circle(
                screen, (255, 255, 100), self.position, int(self.explosion_radius * 0.4)
            )
        else:
            pygame.draw.circle(screen, (100, 100, 100), self.position, self.radius)
            if self.fuse_timer < 1.0:
                flash = int((math.sin(self.fuse_timer * 20) + 1) * 127)
                pygame.draw.circle(
                    screen, (255, flash, 0), self.position, self.radius - 2
                )
            else:
                pygame.draw.circle(
                    screen, (150, 50, 50), self.position, self.radius - 2
                )

    def update(self, dt):
        if self.exploding:
            self.explosion_timer -= dt
            progress = 1 - (self.explosion_timer / 0.3)
            self.explosion_radius = self.max_explosion_radius * progress

            if self.explosion_timer <= 0:
                self.kill()
        else:
            self.fuse_timer -= dt
            if self.fuse_timer <= 0:
                self.explode()

    def explode(self):
        self.exploding = True
        self.explosion_timer = 0.3
        self.radius = self.max_explosion_radius

    def is_exploding(self):
        return self.exploding
