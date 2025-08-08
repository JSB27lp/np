from Game import Game
from Character import Character

game = Game()

pygame.image.load('path/to/spritesheet.png').convert_alpha()
player.spritesheet = 
player = Character()  # Assuming Character is defined in Game.py or imported

while game.running:
    game.process()

game.quit()