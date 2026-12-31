import pygame
import src.util as util
import os

GRAVITY = 0.7

PLAYER_WIDTH = 60
PLAYER_HEIGHT = 60

JUMP_FORCE = -10

bird_image = pygame.image.load(os.path.join("assets/images", "tennis_ball_wings.png"))
bird_image_flap = pygame.image.load(os.path.join("assets/images", "tennis_ball_wings_flap.png"))
bird_mask = pygame.mask.from_surface(bird_image)

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = bird_image.convert_alpha()
        self.rect = self.image.get_rect(center = (200, 450))
        self.mask = bird_mask
        self.current_image = bird_image
        self.velocity = 0

    def jump(self):
        self.velocity = JUMP_FORCE
        self.current_image = bird_image_flap
        
    def update(self):
        self.velocity += GRAVITY 
        self.velocity = util.clamp(self.velocity, -30, 40)
        calculated_angle = self.velocity * 1.5
        
        if self.velocity > 0:
            self.current_image = bird_image
        
        self.image = pygame.transform.rotate(self.current_image, -calculated_angle)
        
        self.rect.y = util.clamp(self.rect.y + self.velocity, -300, 830)