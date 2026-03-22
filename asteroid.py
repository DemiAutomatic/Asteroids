import math
import random

import pygame

from circleshape import CircleShape
from constants import (
    ASTEROID_LUMPINESS,
    ASTEROID_MIN_RADIUS,
    ASTEROID_NUM_VERTICES,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
)
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.vertices = self._generate_lumpy_vertices()

    def _generate_lumpy_vertices(self):
        vertices = []
        num_vertices = ASTEROID_NUM_VERTICES

        for i in range(num_vertices):
            angle = (2 * math.pi * i) / num_vertices
            variation = random.uniform(1 - ASTEROID_LUMPINESS, 1 + ASTEROID_LUMPINESS)
            vertex_radius = self.radius * variation

            x = math.cos(angle) * vertex_radius
            y = math.sin(angle) * vertex_radius
            vertices.append(pygame.Vector2(x, y))

        return vertices

    def get_polygon_points(self):
        return [self.position + vertex for vertex in self.vertices]

    def draw(self, screen):
        points = self.get_polygon_points()
        pygame.draw.polygon(screen, (255, 255, 255), points, 2)

    def update(self, dt):
        self.position += self.velocity * dt

        if self.position.x < -self.radius:
            self.position.x = SCREEN_WIDTH + self.radius
        elif self.position.x > SCREEN_WIDTH + self.radius:
            self.position.x = -self.radius

        if self.position.y < -self.radius:
            self.position.y = SCREEN_HEIGHT + self.radius
        elif self.position.y > SCREEN_HEIGHT + self.radius:
            self.position.y = -self.radius

    def split(self):
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return 100
        elif self.radius <= ASTEROID_MIN_RADIUS * 2:
            score = 50
        else:
            score = 20

        log_event("asteroid_split")
        rndm_angle = random.uniform(20, 50)

        new_velocity1 = self.velocity.rotate(rndm_angle)
        new_velocity2 = self.velocity.rotate(-rndm_angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid1.velocity = new_velocity1 * 1.2
        asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid2.velocity = new_velocity2 * 1.2

        return score

    def get_collision_points(self):
        return self.get_polygon_points()
