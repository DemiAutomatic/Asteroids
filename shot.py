import pygame

from circleshape import CircleShape
from constants import BULLET_RADIUS, BULLET_SPEED


class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, BULLET_RADIUS)
        
    def draw(self, screen):
        pygame.draw.circle(screen, (255, 0, 0), self.position, self.radius)
    
    def update(self, dt):
        self.position += self.velocity * dt