
"""
Alien Invasion - Track 1
DISUKHI AHMED
Runs the Alien Invasion
"""




import sys
import pygame
from settings import Settings
from ship import Ship
from arsenal import Arsenal
from game_stats import GameStats
from alien import Alien
from alien_fleet import AlienFleet

from enemy_arsenal import EnemyArsenal



from time import sleep, time
from button import Button
from hud import HUD


class AlienInvasion:
    """ the Alien Invasion game."""
    def __init__(self) -> None:
        """Initializes the game."""
        pygame.init()
        self.settings = Settings()
        self.settings.initialize_dynamic_settings()

        self.level = 1

        self.screen = pygame.display.set_mode((self.settings.screen_w, self.settings.screen_h))
        pygame.display.set_caption(self.settings.name)

        self.bg_image = pygame.image.load(self.settings.bg_file)
        self.bg_image = pygame.transform.scale(self.bg_image, (self.settings.screen_w, self.settings.screen_h))


        self.game_stats = GameStats(self)
     

        self.running = True
        self.clock = pygame.time.Clock()

        pygame.mixer.init()
        self.laser_sound = pygame.mixer.Sound(self.settings.laser_sound)
        self.laser_sound.set_volume(0.6)

                
        self.charging = False
        self.charge_start = 0

        self.ship = Ship(self, Arsenal(self))
        self.HUD = HUD(self)
        self.alien_fleet = AlienFleet(self)
    #    self.alien_fleet.create_fleet()

        self.play_button = Button(self, "Play")
        self.enemy_arsenal = EnemyArsenal(self)
        
        self.game_active = False
        

    def run_game(self) -> None:
        """Runs the main game"""
        while self.running:
            self._check_events()
            if self.game_active:
                self.ship.update()
                self.alien_fleet.update_fleet()
                self.enemy_arsenal.update_arsenal()
                
                self._check_collisions()
            self._update_screen()
            self.clock.tick(self.settings.FPS)

    def _check_collisions(self) -> None:
        """Checks collisions and round progression."""

        if self.ship.check_collisions(self.alien_fleet.fleet):
            self._check_game_status()

        if self.alien_fleet.check_fleet_bottom():
            self._check_game_status()

        if self.alien_fleet.check_destroyed_status():
            if self.level < 3:
                self.level += 1
            else:
                self.level = 1
                self.settings.increase_difficulty()
                self.game_stats.ships_left += 1
                self.game_stats.update_round()
                self.HUD.update_round()

            self._reset_level()


        self.ship.check_shield_collisions(self.enemy_arsenal.arsenal)

        collisions = self.alien_fleet.check_collisions(self.ship.arsenal.arsenal)
        if self.ship.check_bullet_collisions(self.enemy_arsenal.arsenal):
            self.ship.health -= 1
            # ship has invulnerability frames

        if self.ship.health <= 0:
            self._check_game_status()


        if collisions:
            self.game_stats.update(collisions)
            self.HUD.update_scores()

        self.HUD.update_health()
        self.HUD.update_shield()
        self.HUD.update_charge()
    def _check_game_status(self) -> None:
        """Manages lives and restarts the game when all lives lost."""
        if self.game_stats.ships_left > 0:
            self.game_stats.ships_left -= 1
            self._reset_level()
            

            sleep(0.5)
        else:
            self.game_active = False
            self.game_stats.save_scores()

        print("Game restarted!")

        sleep(0.5)

    def _reset_level(self) -> None:
         """Resets the  level."""
         self.ship.arsenal.arsenal.empty()
         self.enemy_arsenal.arsenal.empty()
         self.alien_fleet.fleet.empty()
         self.alien_fleet.create_fleet()
         self.HUD.update_level()

         self.ship.health = self.settings.ship_health
         self.ship.shield_health = self.settings.shield_health
         self.ship.shield_active = False
         self.ship.dashes_left = self.settings.max_dashes


         self.HUD.update_health()
         self.HUD.update_shield()
         self.HUD.update_charge()

    def restart_game(self) -> None:
        """Resets game settings and starts a new game."""
        self.settings.initialize_dynamic_settings()
        self.game_stats.reset_stats()
        self.level = 1

        self._reset_level()


        self.ship._center_ship()
        self.game_active = True


        self.HUD.update_scores()
        self.HUD.update_round()


        self.HUD.update_scores()

        pygame.mouse.set_visible(False)


    def _check_events(self) -> None:
        """Checks for  events."""
        for event in pygame.event.get():
         if event.type == pygame.QUIT:
            self.running = False
            self.game_stats.save_scores()
            pygame.quit()
            sys.exit()
         elif event.type == pygame.KEYDOWN and self.game_active == True :
            self._check_keydown_events(event)
         elif event.type == pygame.KEYUP:
            self._check_keyup_events(event)
         elif event.type == pygame.MOUSEBUTTONDOWN:
           self._check_button_clicked()

    def _check_button_clicked(self) -> None:
        """Checks if the play button was clicked"""
        mouse_pos = pygame.mouse.get_pos()
        if self.play_button.check_clicked(mouse_pos):
            self.restart_game()
       
    def _check_keyup_events(self, event) -> None:
        """checks  released keys."""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False
        elif event.key == pygame.K_z:
            if self.charging == True:
                if pygame.time.get_ticks() - self.charge_start >= self.settings.charge_time:
                    self.ship.fire_charged()
                    self.laser_sound.play()
                    self.laser_sound.fadeout(250)
                self.charging = False

        elif event.key == pygame.K_x:
            self.ship.shield_active = False
            

    def _check_keydown_events(self, event) -> None:
        """Checks pressed keys."""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        elif event.key == pygame.K_q:
            self.running = False
            self.game_stats.save_scores()
            pygame.quit()
            sys.exit()
        elif event.key == pygame.K_SPACE:
           if self.ship.fire():
                self.laser_sound.play()
                self.laser_sound.fadeout(250)
        elif event.key in (pygame.K_LSHIFT, pygame.K_RSHIFT):
          self.ship.dash()
     
     
        elif event.key == pygame.K_z:
            if self.charging == False:
                self.charging = True
                self.charge_start = pygame.time.get_ticks()


        elif event.key == pygame.K_x:
            if self.ship.shield_health > 0:
                self.ship.shield_active = True


        elif event.key == pygame.K_1:
            self.level = 1
            self._reset_level()
            print("Round 1")

        elif event.key == pygame.K_2:
            self.level = 2
            self._reset_level()
            print("Round 2")

        elif event.key == pygame.K_3:
            self.level = 3
            self._reset_level()
            print("Round 3")

    def _update_screen(self) -> None:
        """Updates the game screen."""
        self.screen.blit(self.bg_image, (0, 0))
        self.ship.draw()
        self.HUD.draw()
        if not self.game_active:
            self.play_button.draw()
            pygame.mouse.set_visible(True)
        self.alien_fleet.draw()
        self.enemy_arsenal.draw()

        pygame.display.flip()   
    
if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()
