import pygame
from pygame.sprite import Sprite
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion
    from alien import Alien


class EnemyBullet(Sprite):
    def __init__(self, game: 'AlienInvasion', alien: 'Alien', direction = 0) -> None:
        """Initializes the enemy bullet."""
        super().__init__()
        self.screen = game.screen
        self.settings = game.settings
        self.color = self.settings.enemy_bullet_color

        self.rect = pygame.Rect(0, 0, self.settings.enemy_bullet_width, self.settings.enemy_bullet_height)
        self.rect.midtop = alien.rect.midbottom
        self.y = float(self.rect.y)

        self.x = float(self.rect.x)

        self.direction = direction


        

    def update(self) -> None:
        """Moves the bullet down and diagonally"""
        self.y += self.settings.enemy_bullet_speed

        self.rect.y = int(self.y)
        self.rect.x = int(self.x)

        self.x += self.direction

    def draw_bullet(self) -> None:
        """Draws the bullet"""
        pygame.draw.rect(self.screen, self.color, self.rect)