import math
import random

import pygame


class Particle:
    def __init__(self, x, y, velocity, color, lifetime, size):
        self.position = pygame.Vector2(x, y)
        self.velocity = velocity
        self.color = color
        self.lifetime = lifetime
        self.max_lifetime = lifetime
        self.size = size

    def update(self, dt):
        self.position += self.velocity * dt
        self.lifetime -= dt
        self.velocity *= 0.98

    def is_alive(self):
        return self.lifetime > 0

    def get_alpha(self):
        return int(255 * (self.lifetime / self.max_lifetime))

    def get_size(self):
        return max(1, int(self.size * (self.lifetime / self.max_lifetime)))


class Explosion(pygame.sprite.Sprite):
    def __init__(self, x, y, size, color=(255, 200, 100)):
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.particles = []
        self.alive = True

        num_particles = int(size * 1.5)

        for _ in range(num_particles):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(50, 200)
            velocity = pygame.Vector2(math.cos(angle) * speed, math.sin(angle) * speed)

            color_variation = random.choice(
                [
                    (255, random.randint(100, 200), 0),
                    (255, 255, random.randint(0, 100)),
                    (255, random.randint(50, 100), 0),
                    (255, 255, 255),
                ]
            )

            lifetime = random.uniform(0.3, 0.8)
            particle_size = random.uniform(2, 6)

            self.particles.append(
                Particle(x, y, velocity, color_variation, lifetime, particle_size)
            )

        for _ in range(num_particles // 3):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(20, 80)
            velocity = pygame.Vector2(math.cos(angle) * speed, math.sin(angle) * speed)

            gray = random.randint(100, 180)
            color_variation = (gray, gray, gray)

            lifetime = random.uniform(0.5, 1.2)
            particle_size = random.uniform(1, 4)

            self.particles.append(
                Particle(x, y, velocity, color_variation, lifetime, particle_size)
            )

    def update(self, dt):
        for particle in self.particles:
            particle.update(dt)

        self.particles = [p for p in self.particles if p.is_alive()]

        if len(self.particles) == 0:
            self.alive = False
            self.kill()

    def draw(self, screen):
        for particle in self.particles:
            size = particle.get_size()
            alpha = particle.get_alpha()

            if size > 0:
                faded_color = (
                    int(particle.color[0] * alpha / 255),
                    int(particle.color[1] * alpha / 255),
                    int(particle.color[2] * alpha / 255),
                )
                pygame.draw.circle(
                    screen,
                    faded_color,
                    (int(particle.position.x), int(particle.position.y)),
                    size,
                )
