"""
Alien Invasion - Track 1
DISUKHI AHMED
Manages the bullets fired by enemies

"""

import pygame
import random
from typing import TYPE_CHECKING
from enemy_bullet import EnemyBullet

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion


class EnemyArsenal:
    """Manages enemy bullets."""
    def __init__(self, game: 'AlienInvasion') -> None:
        """Initializes the enemy arsenal."""
        self.game = game
        self.settings = game.settings
        self.arsenal = pygame.sprite.Group()
        self.last_shot = pygame.time.get_ticks()
        

    def update_arsenal(self) -> None:
        """Fires and updates enemy bullets."""
        self.fire_bullet()
        self.arsenal.update()
        self.remove_bullets_offscreen()

    def remove_bullets_offscreen(self) -> None:
        """Removes bullets that leave  screen."""
        for bullet in self.arsenal.copy():
            if bullet.rect.top >= self.settings.screen_h:
                self.arsenal.remove(bullet)

    def draw(self) -> None:
        """Draws the bullets"""
        for bullet in self.arsenal:
            bullet.draw_bullet()

    def fire_bullet(self) -> bool:
        """Fire a bullet from a random alien."""
        current = pygame.time.get_ticks()

        if current - self.last_shot >= self.settings.enemy_fire_interval:
            aliens = self.game.alien_fleet.fleet.sprites()

            if aliens:
                alien = random.choice(aliens)
                if self.game.level == 1:
                    bullet = EnemyBullet(self.game, alien, 0)
                    self.arsenal.add(bullet)

                elif self.game.level == 2 or self.game.level == 3:
                    bullet1 = EnemyBullet(self.game, alien, -2)
                    bullet2 = EnemyBullet(self.game, alien, 0)
                    bullet3 = EnemyBullet(self.game, alien, 2)

                    self.arsenal.add(bullet1)
                    self.arsenal.add(bullet2)
                    self.arsenal.add(bullet3)

                self.last_shot = current
                return True
        return False