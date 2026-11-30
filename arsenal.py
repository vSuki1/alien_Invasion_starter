
import pygame
from typing import TYPE_CHECKING
from bullet import Bullet
from charged_bullet import ChargedBullet

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion



class Arsenal:
    def __init__(self, game: 'AlienInvasion') -> None:
        """Initializes the arsenal."""
        self.game = game
        self.settings = game.settings
        self.arsenal = pygame.sprite.Group()

    def update_arsenal(self) -> None:
        """Updates the bullets in the arsenal."""
        self.arsenal.update()
        self.remove_bullets_offscreen()

    def remove_bullets_offscreen(self) -> None:
        """Removes bullets that leave  screen."""
        for bullet in self.arsenal.copy():
            if bullet.rect.bottom <= 0:
                self.arsenal.remove(bullet)

    def draw(self) -> None:
        """Draws the bullets on screen."""
        for bullet in self.arsenal:
            bullet.draw_bullet()

    def fire_bullet(self) -> bool:
        """Fires a normal bullet"""
        if len(self.arsenal) < self.settings.bullet_amount:
            new_bullet = Bullet(self.game)
            self.arsenal.add(new_bullet)
            return True
        return False



    def fire_charged_bullet(self) -> bool:
        """Fire a charged laser """
        if len(self.arsenal) < self.settings.bullet_amount:
            bullet = ChargedBullet(self.game)
            self.arsenal.add(bullet)
            return True
        return False