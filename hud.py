
"""
Alien Invasion - Track 1
DISUKHI AHMED
Displays scores, lives, rounds, levels, charged shots and all health on the screen

"""




import pygame.font
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion

class HUD:

    def __init__(self, game: 'AlienInvasion') -> None:
        self.game = game
        self.settings = game.settings
        self.screen = game.screen
        self.boundaries = game.screen.get_rect()
        self.game_stats = game.game_stats
        self.font = pygame.font.Font(self.settings.font_file, self.settings.Hud_font_size)
        self.small_font = pygame.font.Font(self.settings.font_file, self.settings.Hud_small_font_size)
        
        self.padding = 20
        self.update_scores()
        self._setup_life_image()
        self._setup_dash_image()
        self.update_round()
        self.update_level()
        self.update_health()
        self.update_shield()
        self.update_charge()





    def _setup_life_image(self) -> None:
        """Creates the ship image hud."""
        self.life_image = pygame.image.load(self.settings.ship_file)
        self.life_image = pygame.transform.scale(self.life_image, (self.settings.ship_w, self.settings.ship_h))
        self.life_rect = self.life_image.get_rect()

 

    def _setup_dash_image(self) -> None:
        """Creates the dash hud."""
        dash_str = "d"
        self.dash_image = self.small_font.render(dash_str, True, self.settings.text_color, None)
        self.dash_rect = self.dash_image.get_rect()
        self.dash_rect.right = self.boundaries.right - self.padding
        self.dash_rect.bottom = self.boundaries.bottom - self.padding

    def update_charge(self) -> None:
        """Updates the charged shot color"""
        self.charge_color = (60, 60, 60)

        if self.game.charging:
            self.charge_color = (255, 255, 0)

            if pygame.time.get_ticks() - self.game.charge_start >= self.settings.charge_time:
                self.charge_color = (0, 255, 0)

    def update_scores(self) -> None:
        """Updates the score, max score and hi score on hud"""
        self._update_max_score()
        self._update_score()
        self._update_hi_score()

    def _update_score(self) -> None:
        """Updates the score on hud"""
        score_str = f'Score: {self.game_stats.score:,.0f}'
        self.score_image = self.font.render(score_str, True, self.settings.text_color, None)
        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.boundaries.right - self.padding
        self.score_rect.top = self.max_score_rect.bottom + self.padding

    def _update_max_score(self) -> None:
        """Updates the max score on hud"""
        max_score_str = f'Max-Score: {self.game_stats.max_score:,.0f}'
        self.max_score_image = self.font.render(max_score_str, True, self.settings.text_color, None)
        self.max_score_rect = self.max_score_image.get_rect()
        self.max_score_rect.right = self.boundaries.right - self.padding
        self.max_score_rect.top = self.padding


    def _update_hi_score(self) -> None:
        """Updates the hi score on hud"""
        hi_score_str = f'Hi-Score: {self.game_stats.hi_score:,.0f}'
        self.hi_score_image = self.font.render(hi_score_str, True, self.settings.text_color, None)
        self.hi_score_rect = self.hi_score_image.get_rect()
        self.hi_score_rect.midtop = (self.boundaries.centerx, self.padding)

    def update_round(self) -> None:
        """Updates the round on hud"""
        round_str = f'Round: {self.game_stats.round:,.0f}'
        self.round_image = self.small_font.render(round_str, True, self.settings.text_color, None)
        self.round_rect = self.round_image.get_rect()
        self.round_rect.left = self.padding
        self.round_rect.bottom = self.boundaries.bottom - 50


    def update_level(self) -> None:
        level_str = f'Level: {self.game.level}'
        self.level_image = self.small_font.render(level_str, True, self.settings.text_color, None)
        self.level_rect = self.level_image.get_rect()
        self.level_rect.bottom = self.boundaries.bottom - 20

    def update_health(self) -> None:
        """Updates the ship health on hud"""
        health_str = f'Health: {self.game.ship.health}'
        self.health_image = self.small_font.render(health_str, True, self.settings.text_color, None)
        self.health_rect = self.health_image.get_rect()
        self.health_rect.right = self.boundaries.right - self.padding
        self.health_rect.bottom = self.boundaries.bottom - 80


    def update_shield(self) -> None:
        """Updates the shield health on hud"""
        shield_str = f'Shield: {self.game.ship.shield_health}'
        self.shield_image = self.small_font.render(shield_str, True, self.settings.text_color, None)
        self.shield_rect = self.shield_image.get_rect()
        self.shield_rect.right = self.boundaries.right - self.padding
        self.shield_rect.bottom = self.boundaries.bottom - 50

    def draw_charge(self) -> None:
        """Draws the charge next to the ship."""
        ship_rect = self.game.ship.rect

        self.charge_rect = pygame.Rect(0, 0, ship_rect.width, 5)
        self.charge_rect.left = ship_rect.right + 5
        self.charge_rect.centery = ship_rect.centery

        if self.charge_rect.right > self.boundaries.right:
            self.charge_rect.right = ship_rect.left - 5

        pygame.draw.rect(self.screen, self.charge_color, self.charge_rect)
    
   
    def draw_lives(self) -> None:
        """Draws the ship lives on hud"""
        current_x = self.padding
        current_y = self.padding
        for _ in range(self.game_stats.ships_left):
            self.screen.blit(self.life_image, (current_x, current_y))
            current_x += self.life_rect.width + self.padding


    def draw_dashes(self) -> None:
        """Draws the ship dashes on hud"""
        current_x = self.dash_rect.x
        current_y = self.dash_rect.y

        for _ in range(self.game.ship.dashes_left):
            self.screen.blit(self.dash_image, (current_x, current_y))
            current_x -= self.dash_rect.width + self.padding

    def draw(self) -> None:
        """Draws the hud on the screen."""
        self.screen.blit(self.hi_score_image, self.hi_score_rect)
        self.screen.blit(self.max_score_image, self.max_score_rect)
        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.level_image, self.level_rect)
        self.screen.blit(self.round_image, self.round_rect)
        
        self.screen.blit(self.health_image, self.health_rect)
        self.screen.blit(self.shield_image, self.shield_rect)
        self.draw_lives()
        self.draw_dashes()
        self.draw_charge()
