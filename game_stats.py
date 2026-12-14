
"""
Alien Invasion - Track 1
DISUKHI AHMED
tracks scores,  lives, and rounds, and saves scores.
"""







import json
# from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion

class GameStats:
    def __init__(self, game: 'AlienInvasion') -> None:
        self.game = game
        self.settings = game.settings
        self.max_score = 0
        self.reset_stats()
        self.init_saved_scores()


    def init_saved_scores(self) -> None:
        """Initializes the saved scores from save file"""
        self.path = self.settings.scores_file
        if self.path.exists() and self.path.__sizeof__() > 20:
            contents = self.path.read_text()
            if not contents:
                print("file empty")
            scores = json.loads(contents)
            self.hi_score = scores.get("hi_score", 0)
        else:
            self.hi_score = 0
            self.save_scores()
    
    def reset_stats(self) -> None:
        """Resets the game stats for new game"""
        self.ships_left = self.settings.starting_ship_count
        self.score = 0
        self.round = 1


    def save_scores(self) -> None:
        """Saves the scores to a file"""
        scores = {
            'hi_score': self.hi_score,
        }
        contents = json.dumps(scores, indent=4)
        try: 
            self.path.write_text(contents)
        except FileNotFoundError as e:
            print(f"File not found: {e}")


    def update(self, collisions) -> None:
        """Updates the scores, max score and hi score"""

        self._update_score(collisions)
        self._update_max_score()
        self._update_hi_score()

    def _update_max_score(self) -> None:
        """Updates the max score"""
        if self.score > self.max_score:
            self.max_score = self.score
        print(f"max: {self.max_score}")


    def _update_hi_score(self) -> None:
        """Updates the hi score"""
        if self.score > self.hi_score:
            self.hi_score = self.score
        print(f"max: {self.max_score}")


    def _update_score(self, collisions) -> None:
        """Updates the score"""
        for alien in collisions.values():
            self.score += self.settings.alien_points
        print(f"current score: {self.score}")
        


    def update_round(self) -> None:
        """Updates the round"""
        self.round += 1
        print(self.round)

 
    