import pygame
import sys
import os
import src.util as util
import src.player as player
import src.pipes as pipes
import src.points as points
import random
import src.data as data
import src.background as background

pygame.mixer.init()

DISTANCE = 1000
PIPE_ALIGNMENT = 20

DATA_FILE = "flappybird_savefile_.json"

MINIMUM = 230
MAXIMUM = 650

position_1 = pygame.Vector2(550, 900)
position_2 = pygame.Vector2(970, 900)

bird_image = pygame.image.load(os.path.join("assets/images", "tennis_ball_wings.png"))
bird_mask = pygame.mask.from_surface(bird_image)

SOUNDS = {
    name: pygame.mixer.Sound(os.path.join("assets/sounds", name + ".wav"))
    for name in ("jump", "point", "hit")
}


class game():
    def __init__(self):
        self.current_score = 0
        self.current_state = util.state_machine()
        
        self.player = player.Player()
        
        self.background = background.background(True, pygame.Vector2(0, 0))
        self.background_2 = background.background(True, pygame.Vector2(500,0))
        
        self.court = background.background(False, pygame.Vector2(0, 700))
        self.court_2 = background.background(False, pygame.Vector2(500, 700))
        
        self.pipes = pygame.sprite.Group()
        self.flags = pygame.sprite.Group()
        
        self.player_data = data.player_data(DATA_FILE)
        
        self.b, self.t, self.flag = self.objs(position_1)
        self.b_2, self.t_2, self.flag_2 = self.objs(position_2)
    
    def randomize_y(self, b, t):
        b.rect.y = random.randint(MINIMUM, MAXIMUM)
        t.rect.y = b.rect.y - DISTANCE
    
    def event(self, event):
        if event.type == pygame.QUIT:
            pygame.time.delay(10)
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key != pygame.K_SPACE: return 
            
            if self.current_state.check_state("GAME_OVER"):
                self.reset_game()
                self.current_state.change_state("START_SCREEN")
            
            if self.current_state.check_state("START_SCREEN"):
                self.current_state.change_state("PLAYING")
                
            if self.current_state.check_state("PLAYING"):
                self.player.jump()
                SOUNDS["jump"].play()
                

    def objs(self, pos):
        objects = []
        
        bottom_pipe = pipes.pipe(pos, False)
        top_pipe = pipes.pipe(pygame.Vector2(pos.x, pos.y - DISTANCE), True)
        
        flag = points.flag(pygame.Vector2(pos.x + PIPE_ALIGNMENT, (pos.y + (pos.y - DISTANCE))/2))
        self.flags.add(flag)
        
        objects.append(bottom_pipe)
        objects.append(top_pipe)
        
        for pipe in objects:
            self.pipes.add(pipe)
        
        return bottom_pipe, top_pipe, flag

    def reset_pipes(self):
        self.b.rect.centerx = position_1.x
        self.b.rect.centery = position_1.y
        self.t.rect.centerx = position_1.x
        self.t.rect.centery = position_1.y - DISTANCE
        
        self.b_2.rect.centerx = position_2.x
        self.b_2.rect.centery = position_2.y
        self.t_2.rect.centerx = position_2.x
        self.t_2.rect.centery = position_2.y - DISTANCE
        
        self.flag.rect.centerx = position_1.x + PIPE_ALIGNMENT
        self.flag_2.rect.centerx = position_2.x + PIPE_ALIGNMENT
        
        self.flag.touched = False
        self.flag_2.touched = False
    
    def reset_game(self):
        self.current_score = 0
        
        self.background.current_position = pygame.Vector2(0, 0)
        self.background_2.current_position = pygame.Vector2(500, 0)
        
        self.court.current_position = pygame.Vector2(0, 700)
        self.court_2.current_position = pygame.Vector2(500, 700)
        
        self.player.rect.centerx = 200
        self.player.rect.centery = 450
        
        self.player.image = pygame.transform.rotate(bird_image, 0)
        
        self.reset_pipes()
        
    def draw(self, screen):
        screen.blit(self.background.image, self.background.current_position)
        screen.blit(self.background_2.image, self.background_2.current_position)
        screen.blit(self.court.image, self.court.current_position)
        screen.blit(self.court_2.image, self.court_2.current_position)
                
        text = pygame.font.SysFont(None, 74).render(str(self.current_score), True, (255, 255, 255))
        high_score = pygame.font.SysFont(None, 40).render("highscore: " + str(self.player_data.high_score), True, (255, 255, 255))         
        start = pygame.font.SysFont(None, 50).render("Press 'SPACE' to Start", True, (255, 255, 255))
        
        self.pipes.draw(screen)
                
        screen.blit(self.player.image, self.player.rect)
        screen.blit(text, (250, 100))
        screen.blit(high_score, (300, 0))
        
        if self.current_state.check_state("START_SCREEN") or self.current_state.check_state("GAME_OVER"):
            screen.blit(start, (50, self.player.rect.y - 30))
    
    def update(self, screen):
        if self.current_state.check_state("PLAYING"):
            self.player.update()
            
            self.background.update()
            self.background_2.update()
            
            self.court.update()
            self.court_2.update()
            
            b = self.b.update()
            self.t.update()
            b_2 = self.b_2.update()
            self.t_2.update()
            
            if self.flag.update(self.player, self.b.rect.x) == True:
                self.current_score += 1
                SOUNDS["point"].play()
            if self.flag_2.update(self.player, self.b_2.rect.x) == True:
                self.current_score += 1
                SOUNDS["point"].play()
            
            if b == True:
                self.randomize_y(self.b, self.t)
                self.flag.touched = False
            if b_2 == True:
                self.randomize_y(self.b_2, self.t_2)
                self.flag_2.touched = False
                
        if pygame.sprite.spritecollide(self.player, self.pipes, False, pygame.sprite.collide_mask) or self.player.rect.y >= 700:
            if self.current_state.check_state("PLAYING") == False: return
            self.current_state.change_state("GAME_OVER")
            SOUNDS["hit"].play()
        
        if self.current_score > self.player_data.high_score:
            self.player_data.high_score = self.current_score
            self.player_data.save_data()
        
        self.draw(screen)
            
        
        