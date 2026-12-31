import pygame

SPEED = 4

class flag(pygame.sprite.Sprite):
    def __init__(self, pos):
        super().__init__()
        self.image = pygame.Surface((5, 1000))
        self.rect = self.image.get_rect(center = pos)
        self.touched = False
    
    def update(self, player, pos):
        self.rect.x -= SPEED
        if self.rect.x < -350:
            self.rect.x = ((-350 - SPEED) + 420) + 420
        
        if self.rect.colliderect(player.rect) and self.touched == False:
            self.touched = True
            return True
        else:
            return False
            
            
            
        