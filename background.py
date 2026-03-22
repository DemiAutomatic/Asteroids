import random

import pygame

from constants import (
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
    STAR_COUNT,
    STAR_MAX_SIZE,
    STAR_MIN_SIZE,
)


class Star:
    def __init__(self):
        self.x = random.randint(0, SCREEN_WIDTH)
        self.y = random.randint(0, SCREEN_HEIGHT)
        self.size = random.randint(STAR_MIN_SIZE, STAR_MAX_SIZE)
        brightness = random.randint(100, 255)
        self.color = (brightness, brightness, brightness)
        self.twinkle = random.random() < 0.3
        self.twinkle_speed = random.uniform(2, 5)
        self.twinkle_offset = random.uniform(0, 6.28)

    def get_brightness(self, time):
        if self.twinkle:
            import math

            factor = (math.sin(time * self.twinkle_speed + self.twinkle_offset) + 1) / 2
            factor = 0.5 + factor * 0.5
            return (
                int(self.color[0] * factor),
                int(self.color[1] * factor),
                int(self.color[2] * factor),
            )
        return self.color


class Background:
    def __init__(self):
        self.stars = [Star() for _ in range(STAR_COUNT)]
        self.time = 0
        self.background_image = None
        self.use_image = False

    def load_image(self, path):
        try:
            self.background_image = pygame.image.load(path).convert()
            self.background_image = pygame.transform.scale(
                self.background_image, (SCREEN_WIDTH, SCREEN_HEIGHT)
            )
            self.use_image = True
        except pygame.error:
            print(f"Could not load background image: {path}")
            self.use_image = False

    def create_nebula_background(self):
        surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))

        surface.fill((5, 5, 15))

        for _ in range(50):
            x = random.randint(0, SCREEN_WIDTH)
            y = random.randint(0, SCREEN_HEIGHT)
            radius = random.randint(50, 200)

            color_choice = random.choice(
                [
                    (20, 10, 40),
                    (10, 15, 35),
                    (25, 5, 30),
                ]
            )

            for r in range(radius, 0, -5):
                alpha = int(15 * (r / radius))
                color = (
                    min(255, color_choice[0] + alpha),
                    min(255, color_choice[1] + alpha),
                    min(255, color_choice[2] + alpha),
                )
                pygame.draw.circle(surface, color, (x, y), r)

        self.background_image = surface
        self.use_image = True

    def update(self, dt):
        self.time += dt

    def draw(self, screen):
        if self.use_image and self.background_image:
            screen.blit(self.background_image, (0, 0))
        else:
            screen.fill((10, 10, 20))

        for star in self.stars:
            color = star.get_brightness(self.time)
            if star.size == 1:
                screen.set_at((star.x, star.y), color)
            else:
                pygame.draw.circle(screen, color, (star.x, star.y), star.size)
