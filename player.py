import math

import pygame

from bomb import Bomb
from circleshape import CircleShape
from constants import (
    BOMB_COUNT_START,
    BOMB_DROP_COOLDOWN,
    LINE_WIDTH,
    PLAYER_ACCELERATION,
    PLAYER_FRICTION,
    PLAYER_INVINCIBILITY_TIME,
    PLAYER_LIVES,
    PLAYER_MAX_SPEED,
    PLAYER_RADIUS,
    PLAYER_RESPAWN_TIME,
    PLAYER_SHOOT_COOLDOWN,
    PLAYER_SHOOT_SPEED,
    PLAYER_TURN_SPEED,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
)
from weapons import WeaponType, create_shots


class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.shot_cooldown = 0
        self.bomb_cooldown = 0

        self.velocity = pygame.Vector2(0, 0)

        self.lives = PLAYER_LIVES
        self.respawn_timer = 0
        self.invincibility_timer = 0
        self.is_dead = False

        self.shield_active = False
        self.shield_timer = 0
        self.speed_boost_active = False
        self.speed_boost_timer = 0

        self.current_weapon = WeaponType.STANDARD
        self.bombs_remaining = BOMB_COUNT_START

        self.spawn_x = x
        self.spawn_y = y

        self.shots_group = None
        self.bombs_group = None

    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
        if self.is_dead:
            return

        if self.invincibility_timer > 0:
            if int(self.invincibility_timer * 10) % 2 == 0:
                return

        if self.shield_active:
            pygame.draw.circle(
                screen, (0, 150, 255), self.position, self.radius + 10, 2
            )

        if self.speed_boost_active:
            backward = pygame.Vector2(0, -1).rotate(self.rotation)
            trail_pos = self.position + backward * self.radius
            pygame.draw.circle(screen, (255, 200, 0), trail_pos, 5)

        color = (255, 255, 255)
        if self.speed_boost_active:
            color = (255, 255, 0)
        pygame.draw.polygon(screen, color, self.triangle(), LINE_WIDTH)

        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            backward = pygame.Vector2(0, -1).rotate(self.rotation)
            flame_pos = self.position + backward * self.radius
            flame_length = 10 + (5 * abs(math.sin(pygame.time.get_ticks() * 0.02)))
            flame_end = flame_pos + backward * flame_length
            pygame.draw.line(screen, (255, 100, 0), flame_pos, flame_end, 3)

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def update(self, dt):
        self.shot_cooldown = max(0, self.shot_cooldown - dt)
        self.bomb_cooldown = max(0, self.bomb_cooldown - dt)

        if self.shield_timer > 0:
            self.shield_timer -= dt
            if self.shield_timer <= 0:
                self.shield_active = False

        if self.speed_boost_timer > 0:
            self.speed_boost_timer -= dt
            if self.speed_boost_timer <= 0:
                self.speed_boost_active = False

        if self.is_dead:
            self.respawn_timer -= dt
            if self.respawn_timer <= 0:
                self.respawn()
            return

        if self.invincibility_timer > 0:
            self.invincibility_timer -= dt

        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)

        if keys[pygame.K_w]:
            self.accelerate(dt)
        if keys[pygame.K_s]:
            self.accelerate(-dt * 0.5)

        self.velocity *= PLAYER_FRICTION

        max_speed = PLAYER_MAX_SPEED
        if self.speed_boost_active:
            max_speed *= 1.5

        if self.velocity.length() > max_speed:
            self.velocity = self.velocity.normalize() * max_speed

        self.position += self.velocity * dt

        self.wrap_position()

        if keys[pygame.K_SPACE]:
            self.shoot()

        if keys[pygame.K_1]:
            self.current_weapon = WeaponType.STANDARD
        elif keys[pygame.K_2]:
            self.current_weapon = WeaponType.SPREAD
        elif keys[pygame.K_3]:
            self.current_weapon = WeaponType.LASER
        elif keys[pygame.K_4]:
            self.current_weapon = WeaponType.PLASMA

        if keys[pygame.K_b]:
            self.drop_bomb()

    def accelerate(self, dt):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        acceleration = PLAYER_ACCELERATION
        if self.speed_boost_active:
            acceleration *= 1.5
        self.velocity += forward * acceleration * dt

    def wrap_position(self):
        if self.position.x < -self.radius:
            self.position.x = SCREEN_WIDTH + self.radius
        elif self.position.x > SCREEN_WIDTH + self.radius:
            self.position.x = -self.radius

        if self.position.y < -self.radius:
            self.position.y = SCREEN_HEIGHT + self.radius
        elif self.position.y > SCREEN_HEIGHT + self.radius:
            self.position.y = -self.radius

    def shoot(self):
        if self.shot_cooldown > 0 or self.is_dead:
            return

        self.shot_cooldown = WeaponType.get_cooldown(self.current_weapon)

        if self.shots_group is not None:
            shots = create_shots(
                self.current_weapon,
                self.position.x,
                self.position.y,
                self.rotation,
                self.shots_group,
            )

    def drop_bomb(self):
        if (
            self.bomb_cooldown > 0
            or self.is_dead
            or self.bombs_remaining <= 0
            or self.bombs_group is None
        ):
            return

        self.bomb_cooldown = BOMB_DROP_COOLDOWN
        self.bombs_remaining -= 1
        bomb = Bomb(self.position.x, self.position.y)
        bomb.velocity = self.velocity * 0.3

    def hit(self):
        if self.invincibility_timer > 0 or self.shield_active:
            if self.shield_active:
                self.shield_active = False
                self.shield_timer = 0
            return False

        self.lives -= 1
        if self.lives <= 0:
            return True

        self.is_dead = True
        self.respawn_timer = PLAYER_RESPAWN_TIME
        return False

    def respawn(self):
        self.is_dead = False
        self.position = pygame.Vector2(self.spawn_x, self.spawn_y)
        self.velocity = pygame.Vector2(0, 0)
        self.rotation = 0
        self.invincibility_timer = PLAYER_INVINCIBILITY_TIME

    def activate_shield(self, duration):
        self.shield_active = True
        self.shield_timer = duration

    def activate_speed_boost(self, duration):
        self.speed_boost_active = True
        self.speed_boost_timer = duration

    def is_invincible(self):
        return self.invincibility_timer > 0 or self.shield_active

    def collides_with(self, other):
        distance = self.position.distance_to(other.position)
        if distance > self.radius + other.radius + 10:
            return False

        triangle = self.triangle()
        for point in triangle:
            if point.distance_to(other.position) < other.radius:
                return True

        if self._point_in_triangle(other.position, triangle):
            return True

        for i in range(3):
            p1 = triangle[i]
            p2 = triangle[(i + 1) % 3]
            if self._line_circle_collision(p1, p2, other.position, other.radius):
                return True

        return False

    def _point_in_triangle(self, point, triangle):
        p1, p2, p3 = triangle

        def sign(p1, p2, p3):
            return (p1.x - p3.x) * (p2.y - p3.y) - (p2.x - p3.x) * (p1.y - p3.y)

        d1 = sign(point, p1, p2)
        d2 = sign(point, p2, p3)
        d3 = sign(point, p3, p1)

        has_neg = (d1 < 0) or (d2 < 0) or (d3 < 0)
        has_pos = (d1 > 0) or (d2 > 0) or (d3 > 0)

        return not (has_neg and has_pos)

    def _line_circle_collision(self, p1, p2, circle_center, circle_radius):
        line_vec = p2 - p1
        p1_to_center = circle_center - p1

        line_len = line_vec.length()
        if line_len == 0:
            return p1.distance_to(circle_center) < circle_radius

        line_unitvec = line_vec / line_len
        proj_length = p1_to_center.dot(line_unitvec)

        proj_length = max(0, min(line_len, proj_length))

        closest_point = p1 + line_unitvec * proj_length

        return closest_point.distance_to(circle_center) < circle_radius

    def add_bombs(self, count):
        self.bombs_remaining += count
