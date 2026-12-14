"""
Alien Invasion - Track 1
DISUKHI AHMED
Creates and manages the alien fleet
Starter Code: [Repository URL]
"""






import pygame
from typing import TYPE_CHECKING, Any
from alien import Alien
from boss import Boss

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion

class AlienFleet:
    """Manages the alien fleet."""
    def __init__(self, game: 'AlienInvasion') -> None:
        """Initializes the alien fleet."""
        self.game = game
        self.settings = game.settings
        self.fleet = pygame.sprite.Group()
        self.fleet_direction = self.settings.fleet_direction
        self.fleet_drop_speed = self.settings.fleet_drop_speed

        self.create_fleet()

    def create_fleet(self) -> None:
        """Creates enemies based on the round."""


        self.fleet_direction = self.settings.fleet_direction

        if self.game.level == 3:
            boss = Boss(self, 500, 50)
            self.fleet.add(boss)
            print("Boss created!")
            return
        alien_w = self.settings.alien_w
        alien_h = self.settings.alien_h
        screen_w = self.settings.screen_w
        screen_h = self.settings.screen_h

        fleet_w, fleet_h = self.calculate_fleet_size(alien_w, screen_w, alien_h, screen_h)
        x_offset, y_offset = self.calculate_offsets(alien_w, alien_h, screen_w, fleet_w, fleet_h)

        self._create_rectangle_fleet(alien_w, alien_h, fleet_w, fleet_h, x_offset, y_offset)




    def _create_rectangle_fleet(self, alien_w, alien_h, fleet_w, fleet_h, x_offset, y_offset) -> None:
        """Creates the alien formation."""
        for row in range(fleet_h):
            for col in range(fleet_w):
                current_x = alien_w * col + x_offset
                current_y = alien_h * row + y_offset
                if col % 2 == 0 or row % 2 == 0:
                    continue
                self._create_alien(current_x, current_y)
   
    def calculate_offsets(self, alien_w, alien_h, screen_w, fleet_w, fleet_h) -> tuple[int, int]:
        """Calculates the position of  fleet"""
        half_screen = self.settings.screen_h//2
        fleet_horizontal_space = fleet_w * alien_w
        fleet_vertical_space = fleet_h * alien_h

        x_offset = int((screen_w-fleet_horizontal_space)//2)
        y_offset = int((half_screen-fleet_vertical_space)//2)

        return x_offset, y_offset
   
   
    def calculate_fleet_size(self, alien_w, screen_w, alien_h, screen_h) -> Any:
        """Calculates the number of rows and columns for fleet"""
        fleet_w = (screen_w//alien_w)
     #   fleet_h = ((screen_h / 2) // alien_h)
        fleet_h = ((screen_h / 2) // alien_h)

        if fleet_w % 2 == 0:
            fleet_w -= 1
        else:
            fleet_w -= 2

        if fleet_h % 2 == 0:
            fleet_h -= 1
        else:
            fleet_h -= 2

        return int(fleet_w), int(fleet_h)

    def _create_alien(self, current_x: int, current_y: int):
        """Creates and adds an alien to the fleet."""
        new_alien = Alien(self, current_x, current_y)
        
        self.fleet.add(new_alien)

    def check_fleet_edges(self) -> None:
        """Checks if the fleet reaches the screen edges."""
        alien: 'Alien'
        for alien in self.fleet:
            if alien.check_edges():
                if self.game.level == 1:
                     self._drop_alien_fleet()
                self.fleet_direction *= -1
                break

    def _drop_alien_fleet(self) -> None:
        """Moves the fleet down when it hits side of screen"""
        for alien in self.fleet:
            alien.y += self.fleet_drop_speed
    
    def update_fleet(self) -> None:
        """Updates the movement of the fleet."""
        self.check_fleet_edges()
        self.fleet.update()
    def draw(self) -> None:
        """Draws the enemies on the screen."""
        alien: 'Alien'
        for alien in self.fleet:
            alien.draw_alien()


    def check_fleet_bottom(self) -> bool:
        """Checks if aliens reach the bottom."""
        for alien in self.fleet:
            if alien.rect.bottom >= self.settings.screen_h:
                return True
        return False

    def check_collisions(self, bullets):
        """Checks bullet collisions and applies damage."""
        collision_alien = pygame.sprite.groupcollide(self.fleet, bullets, False, True)

        for alien in collision_alien:
                

            alien.health -= collision_alien[alien][0].damage


            print("Alien health:", alien.health)

            if alien.health <= 0:
                alien.kill()

        return collision_alien

    def check_destroyed_status(self) -> bool:
        """Checks if all enemies are destroyed."""
        return not self.fleet