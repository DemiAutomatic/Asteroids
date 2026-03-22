import pygame


class UI:
    def __init__(self):
        pygame.font.init()
        self.font_large = pygame.font.Font(None, 48)
        self.font_medium = pygame.font.Font(None, 36)
        self.font_small = pygame.font.Font(None, 24)

    def draw_score(self, screen, score):
        score_text = self.font_large.render(f"Score: {score}", True, (255, 255, 255))
        screen.blit(score_text, (20, 20))

    def draw_lives(self, screen, lives):
        lives_text = self.font_medium.render(f"Lives: {lives}", True, (255, 255, 255))
        screen.blit(lives_text, (20, 70))

        for i in range(lives):
            x = 120 + i * 30
            y = 78
            size = 10
            points = [
                (x, y - size),
                (x - size * 0.6, y + size * 0.6),
                (x + size * 0.6, y + size * 0.6),
            ]
            pygame.draw.polygon(screen, (255, 255, 255), points, 2)

    def draw_weapon(self, screen, weapon_type, screen_width):
        weapon_names = {
            "standard": "Standard",
            "spread": "Spread Shot",
            "laser": "Laser",
            "plasma": "Plasma",
        }
        weapon_name = weapon_names.get(weapon_type, weapon_type.title())
        weapon_text = self.font_medium.render(
            f"Weapon: {weapon_name}", True, (0, 255, 255)
        )
        text_rect = weapon_text.get_rect()
        screen.blit(weapon_text, (screen_width - text_rect.width - 20, 20))

    def draw_powerup_status(
        self, screen, shield_active, speed_boost_active, bombs_remaining, screen_width
    ):
        y_offset = 60

        if shield_active:
            shield_text = self.font_small.render("SHIELD ACTIVE", True, (0, 255, 0))
            text_rect = shield_text.get_rect()
            screen.blit(shield_text, (screen_width - text_rect.width - 20, y_offset))
            y_offset += 25

        if speed_boost_active:
            speed_text = self.font_small.render("SPEED BOOST", True, (255, 255, 0))
            text_rect = speed_text.get_rect()
            screen.blit(speed_text, (screen_width - text_rect.width - 20, y_offset))
            y_offset += 25

        if bombs_remaining > 0:
            bomb_text = self.font_small.render(
                f"Bombs: {bombs_remaining} [B]", True, (255, 128, 0)
            )
            text_rect = bomb_text.get_rect()
            screen.blit(bomb_text, (screen_width - text_rect.width - 20, y_offset))

    def draw_game_over(self, screen, score, screen_width, screen_height):
        overlay = pygame.Surface((screen_width, screen_height), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))

        game_over_text = self.font_large.render("GAME OVER", True, (255, 0, 0))
        text_rect = game_over_text.get_rect(
            center=(screen_width // 2, screen_height // 2 - 50)
        )
        screen.blit(game_over_text, text_rect)

        score_text = self.font_medium.render(
            f"Final Score: {score}", True, (255, 255, 255)
        )
        score_rect = score_text.get_rect(
            center=(screen_width // 2, screen_height // 2 + 10)
        )
        screen.blit(score_text, score_rect)

        restart_text = self.font_small.render(
            "Press R to Restart or ESC to Quit", True, (200, 200, 200)
        )
        restart_rect = restart_text.get_rect(
            center=(screen_width // 2, screen_height // 2 + 60)
        )
        screen.blit(restart_text, restart_rect)

    def draw_respawn_message(self, screen, countdown, screen_width, screen_height):
        if countdown > 0:
            text = self.font_medium.render(
                f"Respawning in {countdown:.1f}...", True, (255, 255, 0)
            )
            text_rect = text.get_rect(center=(screen_width // 2, screen_height // 2))
            screen.blit(text, text_rect)

    def draw_controls_help(self, screen, screen_height):
        controls = "WASD: Move | SPACE: Shoot | 1-4: Weapons | B: Bomb"
        text = self.font_small.render(controls, True, (128, 128, 128))
        text_rect = text.get_rect()
        screen.blit(text, (20, screen_height - 30))
