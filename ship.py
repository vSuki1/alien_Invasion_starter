import pygame
from settings import Settings

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion
    from arsenal import Arsenal

class Ship:
    

    def __init__(self, game: 'AlienInvasion', arsenal: 'Arsenal') -> None:
        """Initializes the ship and its abilities."""
        self.game = game
        self.settings = game.settings
        self.screen = game.screen
        self.boundaries = game.screen.get_rect()

        self.image = pygame.image.load(self.settings.ship_file)
        self.image = pygame.transform.scale(self.image,
            (self.settings.ship_w, self.settings.ship_h)
        )

        self.rect = self.image.get_rect()
        self._center_ship()
        self.moving_right = False
        self.moving_left = False
        self.arsenal = arsenal

        self.dashes_left = self.settings.max_dashes

        self.shield_active = False  
        self.shields_left = 1      

        self.shield_health = self.settings.shield_health

        self.shield = pygame.sprite.Sprite()
        self.shield.rect = pygame.Rect(0, 0, self.rect.width, 10)
        self.health = self.settings.ship_health
        

    def _center_ship(self) -> None:
        """Centers the ship"""
        self.rect.midbottom = self.boundaries.midbottom
        self.x = float(self.rect.x)


    def update(self) -> None:
        """Updates the ship bullets and shield position."""
        self._update_ship_movement()
        self.arsenal.update_arsenal()


        self.shield.rect.x = self.rect.x
        self.shield.rect.y = self.rect.y - 15

    def _update_ship_movement(self) -> None:
        """Moves the ship within the  boundaries."""
        temp_speed = self.settings.ship_speed
        if self.moving_right and self.rect.right < self.boundaries.right:
            self.x += temp_speed
        if self.moving_left and self.rect.left > self.boundaries.left:
            self.x -= temp_speed
        self.rect.x = self.x

    def draw(self) -> None:
        """Draws the ship, bullets, and shield."""
        self.arsenal.draw()
        self.screen.blit(self.image, self.rect)
       
        if self.shield_active:
             pygame.draw.rect(self.screen, (0, 150, 255), self.shield.rect)






    def check_shield_collisions(self, bullets) -> None:
        """Checks shield collisions and  shield health."""
        if self.shield_active:
            collision_shield = pygame.sprite.spritecollide(self.shield, bullets, True)

            if collision_shield:
                self.shield_health -= 1
                print("shield health:", self.shield_health)

                if self.shield_health <= 0:
                    self.shield_health = 0
                    self.shield_active = False
                    print("Shield broken!")
        
    
    def fire(self) -> bool:
        """Fires a normal bullet."""
        return self.arsenal.fire_bullet()

    def fire_charged(self) -> bool:
         """Fires a charged bullet."""
         return self.arsenal.fire_charged_bullet()

    def dash(self) -> None:
        """Moves the ship using dash."""
        if self.dashes_left <= 0:
            return
        if self.moving_right:
            self.x += self.settings.dash_distance
            if self.x + self.rect.width > self.boundaries.right:
                self.x = self.boundaries.right - self.rect.width # 1160

        elif self.moving_left:
            self.x -= self.settings.dash_distance
            if self.x < self.boundaries.left:
                self.x = self.boundaries.left
        else:
            return

        self.rect.x = int(self.x)
        self.dashes_left -= 1
        print(self.dashes_left)

    def activate_shield(self) -> None:
        """Acivate shield if AVAILABLE."""
        if self.shields_left > 0 and self.shield_active == False:
            self.shield_active = True
            self.shields_left -= 1



    def check_bullet_collisions(self, bullets):
        """Checks and removes bullets that hit the ship."""
        return pygame.sprite.spritecollide(self, bullets, True)
            

    def check_collisions(self, aliens) -> bool:
        """Checks if the ship collides with an alien."""
        return pygame.sprite.spritecollideany(self, aliens) is not None
