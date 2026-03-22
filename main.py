import sys

import pygame

from asteroid import Asteroid
from asteroidfield import AsteroidField
from background import Background
from bomb import Bomb
from constants import (
    ASTEROID_MIN_RADIUS,
    PLAYER_LIVES,
    SCORE_LARGE_ASTEROID,
    SCORE_MEDIUM_ASTEROID,
    SCORE_SMALL_ASTEROID,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
)
from explosion import Explosion
from logger import log_event, log_state
from player import Player
from powerup import PowerUp, ShieldPowerUp, SpeedPowerUp, spawn_random_powerup
from shot import LaserShot, PlasmaShot, Shot, SpreadShot
from ui import UI


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    pygame.display.set_caption("Asteroids")

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    score = 0
    game_over = False

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    explosions = pygame.sprite.Group()
    powerups = pygame.sprite.Group()
    bombs = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (updatable, drawable, asteroids)
    AsteroidField.containers = updatable
    Shot.containers = (updatable, drawable, shots)
    SpreadShot.containers = (updatable, drawable, shots)
    LaserShot.containers = (updatable, drawable, shots)
    PlasmaShot.containers = (updatable, drawable, shots)
    Explosion.containers = (updatable, drawable, explosions)
    PowerUp.containers = (updatable, drawable, powerups)
    ShieldPowerUp.containers = (updatable, drawable, powerups)
    SpeedPowerUp.containers = (updatable, drawable, powerups)
    Bomb.containers = (updatable, drawable, bombs)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    player.shots_group = shots
    player.bombs_group = bombs
    asteroid_field = AsteroidField()

    background = Background()
    background.create_nebula_background()

    ui = UI()

    def reset_game():
        nonlocal score, game_over, player, asteroid_field

        for group in [asteroids, shots, explosions, powerups, bombs]:
            for sprite in group:
                sprite.kill()

        score = 0
        game_over = False

        player.kill()
        player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
        player.shots_group = shots
        player.bombs_group = bombs

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            if event.type == pygame.KEYDOWN:
                if game_over:
                    if event.key == pygame.K_r:
                        reset_game()
                    elif event.key == pygame.K_ESCAPE:
                        return

        background.update(dt)
        background.draw(screen)

        if not game_over:
            updatable.update(dt)

            if not player.is_dead:
                for asteroid in asteroids:
                    if player.collides_with(asteroid):
                        log_event("player_hit")
                        if player.hit():
                            game_over = True
                            print("Game Over!")
                        else:
                            Explosion(player.position.x, player.position.y, 30)
                        break

            for shot in list(shots):
                for asteroid in list(asteroids):
                    if shot.collides_with(asteroid):
                        log_event("asteroid_shot")

                        if asteroid.radius <= ASTEROID_MIN_RADIUS:
                            score += SCORE_SMALL_ASTEROID
                        elif asteroid.radius <= ASTEROID_MIN_RADIUS * 2:
                            score += SCORE_MEDIUM_ASTEROID
                        else:
                            score += SCORE_LARGE_ASTEROID

                        Explosion(
                            asteroid.position.x,
                            asteroid.position.y,
                            asteroid.radius,
                        )

                        spawn_random_powerup(asteroid.position.x, asteroid.position.y)

                        asteroid.split()
                        shot.kill()
                        break

            for bomb in list(bombs):
                if bomb.is_exploding():
                    for asteroid in list(asteroids):
                        if bomb.collides_with(asteroid):
                            if asteroid.radius <= ASTEROID_MIN_RADIUS:
                                score += SCORE_SMALL_ASTEROID
                            elif asteroid.radius <= ASTEROID_MIN_RADIUS * 2:
                                score += SCORE_MEDIUM_ASTEROID
                            else:
                                score += SCORE_LARGE_ASTEROID

                            Explosion(
                                asteroid.position.x,
                                asteroid.position.y,
                                asteroid.radius,
                            )

                            asteroid.split()

            if not player.is_dead:
                for powerup in list(powerups):
                    if player.collides_with(powerup):
                        powerup.apply(player)
                        log_event("powerup_collected")

        for obj in drawable:
            obj.draw(screen)

        ui.draw_score(screen, score)
        ui.draw_lives(screen, player.lives)

        from weapons import WeaponType

        weapon_name = WeaponType.get_name(player.current_weapon)
        ui.draw_weapon(screen, weapon_name.lower(), SCREEN_WIDTH)

        ui.draw_powerup_status(
            screen,
            player.shield_active,
            player.speed_boost_active,
            player.bombs_remaining,
            SCREEN_WIDTH,
        )

        ui.draw_controls_help(screen, SCREEN_HEIGHT)

        if player.is_dead and not game_over:
            ui.draw_respawn_message(
                screen, player.respawn_timer, SCREEN_WIDTH, SCREEN_HEIGHT
            )

        if game_over:
            ui.draw_game_over(screen, score, SCREEN_WIDTH, SCREEN_HEIGHT)

        pygame.display.flip()
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
