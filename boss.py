"""
Alien Invasion - Track 1
DISUKHI AHMED
Creates and controls the boss
Starter Code: [Repository URL]
"""

import pygame
from pygame.sprite import Sprite
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_fleet import AlienFleet


class Boss(Sprite):
    

    def __init__(self, fleet: 'AlienFleet', x: float, y: float) -> None:
        """Initializes the boss."""
        super().__init__()
        self.fleet = fleet
        self.screen = fleet.game.screen
        self.boundaries = fleet.game.screen.get_rect()
        self.settings = fleet.game.settings

        self.image = pygame.image.load(self.settings.alien_file)
        self.image = pygame.transform.scale(self.image, (200, 200))

        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

        self.x = float(self.rect.x)
        self.y = float(self.rect.y)

        self.health = 30

    def update(self) -> None:
        """Updates the boss position."""
        temp_speed = self.settings.fleet_speed

        self.x += temp_speed * self.fleet.fleet_direction
        self.rect.x = self.x
        self.rect.y = self.y

    def check_edges(self) -> bool:
        """Checks if the boss reaches each screen edge."""
        return (self.rect.right >= self.boundaries.right or self.rect.left <= self.boundaries.left)

    def draw_alien(self) -> None:
        """Draws the boss"""
        self.screen.blit(self.image, self.rect)
        