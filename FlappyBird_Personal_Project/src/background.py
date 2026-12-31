import os
import pygame

background_image = pygame.image.load(os.path.join("assets/images", "background.png"))
court_image = pygame.image.load(os.path.join("assets/images", "court.png"))

BG_SPEED = 2
COURT_SPEED = 4

class background(pygame.sprite.Sprite):
    def __init__(self, bg, pos):
        super().__init__()
        
        self.bg = bg
        
        if bg == True:
            self.image = background_image.convert_alpha()
        else:
            self.image = court_image.convert_alpha()
            
        self.current_position = pos
    
    def update(self):
        if self.bg:
            self.current_position.x -= BG_SPEED
            if self.current_position.x <= -500:
                self.current_position = pygame.Vector2(500, 0)
        else:
            self.current_position.x -= COURT_SPEED
            if self.current_position.x <= -500:
                self.current_position = pygame.Vector2(500, 700)
            
        