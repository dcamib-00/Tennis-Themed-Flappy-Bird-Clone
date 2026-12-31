import pygame
import src.game as game
import os

SCREEN_WIDTH = 500
SCREEN_HEIGHT = 900

RUNNING = True

#https://sfxmint.com/guides/pygame-sound-effects

pygame.init() 
pygame.mixer.init()
pygame.mixer.set_num_channels(16)

pygame.mixer.music.load(os.path.join("assets/sounds", "music.mp3"))
pygame.mixer.music.set_volume(0.6)
pygame.mixer.music.play(-1)

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

pygame.display.set_caption("Flappy Bird Personal Project")

state = game.game() 
            
def main():
    while RUNNING == True:
        for event in pygame.event.get():
            state.event(event)
                        
        pygame.time.Clock().tick(60)
        state.update(screen)
        pygame.display.update()

if __name__ == '__main__':
    main()