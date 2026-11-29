import pygame
import random
from typing import TYPE_CHECKING
from enemy_bullet import EnemyBullet

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion


class EnemyArsenal:
    def __init__(self, game: 'AlienInvasion') -> None:
        self.game = game
        self.settings = game.settings
        self.arsenal = pygame.sprite.Group()
        self.last_shot = pygame.time.get_ticks()

    def update_arsenal(self) -> None:
        self.fire_bullet()
        self.arsenal.update()
        self.remove_bullets_offscreen()

    def remove_bullets_offscreen(self) -> None:
        for bullet in self.arsenal.copy():
            if bullet.rect.top >= self.settings.screen_h:
                self.arsenal.remove(bullet)

    def draw(self) -> None:
        for bullet in self.arsenal:
            bullet.draw_bullet()

    def fire_bullet(self) -> bool:
        """Fire a bullet from a random alien."""
        current = pygame.time.get_ticks()

        if current - self.last_shot >= self.settings.enemy_fire_interval:
            aliens = self.game.alien_fleet.fleet.sprites()

            if aliens:
                alien = random.choice(aliens)
                new_bullet = EnemyBullet(self.game, alien)
                self.arsenal.add(new_bullet)
                self.last_shot = current
                return True
        return False