import pygame

from constants import PLAYER_SHOOT_SPEED


class WeaponType:
    STANDARD = 0
    SPREAD = 1
    LASER = 2
    PLASMA = 3

    NAMES = ["Standard", "Spread", "Laser", "Plasma"]
    COLORS = [(255, 0, 0), (255, 165, 0), (0, 255, 0), (138, 43, 226)]
    COOLDOWNS = [0.3, 0.15, 0.1, 0.6]

    @staticmethod
    def get_name(weapon_type):
        return WeaponType.NAMES[weapon_type]

    @staticmethod
    def get_color(weapon_type):
        return WeaponType.COLORS[weapon_type]

    @staticmethod
    def get_cooldown(weapon_type):
        return WeaponType.COOLDOWNS[weapon_type]

    @staticmethod
    def next_weapon(current):
        return (current + 1) % len(WeaponType.NAMES)


def create_shots(weapon_type, x, y, rotation, shots_group):
    from shot import LaserShot, PlasmaShot, Shot, SpreadShot

    shots = []
    forward = pygame.Vector2(0, 1).rotate(rotation)

    if weapon_type == WeaponType.STANDARD:
        shot = Shot(x, y)
        shot.velocity = forward * PLAYER_SHOOT_SPEED
        shots.append(shot)

    elif weapon_type == WeaponType.SPREAD:
        for angle_offset in [-15, 0, 15]:
            shot = SpreadShot(x, y)
            spread_dir = forward.rotate(angle_offset)
            shot.velocity = spread_dir * (PLAYER_SHOOT_SPEED * 1.2)
            shots.append(shot)

    elif weapon_type == WeaponType.LASER:
        shot = LaserShot(x, y, rotation)
        shot.velocity = forward * (PLAYER_SHOOT_SPEED * 1.5)
        shots.append(shot)

    elif weapon_type == WeaponType.PLASMA:
        shot = PlasmaShot(x, y)
        shot.velocity = forward * (PLAYER_SHOOT_SPEED * 0.6)
        shots.append(shot)

    return shots
