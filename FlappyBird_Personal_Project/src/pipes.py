import pygame
import os

pipe_image = pygame.image.load(os.path.join("assets/images", "ball_can.png"))
pipe_image = pygame.transform.scale(pipe_image, (100, 820))
pipe_mask = pygame.mask.from_surface(pipe_image)

SPEED = 4

class pipe(pygame.sprite.Sprite):
    def __init__(self, pos, top):
        super().__init__()
        self.image = pipe_image.convert_alpha()
        self.rect = self.image.get_rect(center = pos)
        self.mask = pipe_mask
        self.top = top
        
        if self.top != True: return
        
        flipped_image = pygame.transform.flip(self.image, False, True)
        self.image = flipped_image
    
    def update(self):
        
        self.rect.x -= SPEED
        if self.rect.x > -350: return False
        self.rect.x = ((-350 - SPEED) + 420) + 420
        return True
            
        
        
        
        