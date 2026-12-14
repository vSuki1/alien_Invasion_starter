


"""
Alien Invasion - Track 1
DISUKHI AHMED
Stores the settings for the game
"""



from pathlib import Path
class Settings:
    """Stores all game settings."""

    def __init__(self) -> None:
        """Initializes the game settings."""

        self.name: str = 'Alien Invasion - Track 1'
        self.screen_w = 1200
        self.screen_h = 800
        self.FPS = 60
        self.bg_file = Path.cwd() / 'Assets' / 'images' / 'Starbasesnow.png'
        self.difficuly_scale = 1.1
        self.scores_file = Path.cwd() / 'Assets' / 'file' / 'scores.json'

        self.ship_file = Path.cwd() / 'Assets' / 'images' / 'ship2(no bg).png'
        self.ship_w = 40
        self.ship_h = 60

        self.ship_health = 5
        self.shield_health = 5

        self.bullet_file = Path.cwd() / 'Assets' / 'images' / 'laserBlast.png'
        self.laser_sound = Path.cwd() / 'Assets' / 'sound' / 'laser.mp3'


        self.alien_file = Path.cwd() / 'Assets' / 'images' / 'enemy_4.png'
        self.alien_w = 40
        self.alien_h = 40
        self.fleet_direction = 1


        self.button_w = 200
        self.button_h = 50
        self.button_color = (0, 255, 0)

        self.text_color = (255, 255, 255)
        self.button_font_size = 48
        self.Hud_font_size = 36
        self.Hud_small_font_size = 24
        
        self.font_file = Path.cwd() / 'Assets' / 'Fonts' / 'Silkscreen' / 'Silkscreen-Regular.ttf'

        self.enemy_bullet_speed = 5
        self.enemy_bullet_width = 6
        self.enemy_bullet_height = 15
        self.enemy_bullet_color = (255, 60, 60)
        self.enemy_fire_interval = 500



    def initialize_dynamic_settings(self) -> None:
            """Initializes settings that change throughout the game"""
            self.ship_speed = 3
            self.starting_ship_count = 3

            self.bullet_w = 25
            self.bullet_h = 80
            self.bullet_speed = 7
            self.bullet_amount = 5

            self.fleet_speed = 1.5
            self.fleet_drop_speed = 40
            self.alien_points = 50



            self.dash_distance = 150
            self.max_dashes = 3
            self.dash_recharge_kills = 1



            self.charge_time = 500
            self.charged_bullet_w = 60       
            self.charged_bullet_h = 120      
            self.charged_bullet_speed = 10   

            self.shield_active = False  # NEW


    def increase_difficulty(self) -> None:
        """Increases the difficulty of the game."""
        self.ship_speed *= self.difficuly_scale
        self.bullet_speed *= self.difficuly_scale
        self.fleet_speed *= self.difficuly_scale


        self.enemy_bullet_speed *= self.difficuly_scale
        self.enemy_fire_interval /= self.difficuly_scale

       