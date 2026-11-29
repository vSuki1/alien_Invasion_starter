import pygame
from pygame.sprite import Sprite
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion
    from alien import Alien


class EnemyBullet(Sprite):
    def __init__(self, game: 'AlienInvasion', alien: 'Alien') -> None:
        super().__init__()
        self.screen = game.screen
        self.settings = game.settings
        self.color = self.settings.enemy_bullet_color

        self.rect = pygame.Rect(0, 0, self.settings.enemy_bullet_width, self.settings.enemy_bullet_height)
        self.rect.midtop = alien.rect.midbottom
        self.y = float(self.rect.y)

    def update(self) -> None:
        self.y += self.settings.enemy_bullet_speed
        self.rect.y = int(self.y)

    def draw_bullet(self) -> None:
        pygame.draw.rect(self.screen, self.color, self.rect)