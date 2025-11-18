import pygame 
import random 

PIPE_WIDTH = 80
PIPE_GAP = 150 


class PipeManager:
    def __init__(self,width,height):
        self.screen_width = width
        self.screen_height = height 
        self.pipes = [] 

    def create_pipe(self):
        height = random.randint(150,450)
        top_pipe = pygame.Rect(self.screen_width, 0, PIPE_WIDTH , height - PIPE_GAP//2)
        bottom_pipe = pygame.Rect(self.screen_width ,height + PIPE_GAP//2 , PIPE_WIDTH, self.screen_height - height - PIPE_GAP//2)
        return top_pipe , bottom_pipe

    def spawn(self):
        self.pipes.extend(self.create_pipe())

    def move(self):
        for pipe in self.pipes:
            pipe.x -= 3
            
        self.pipes = [p for p in self.pipes if p.right  > 0 ] 

    def draw(self,screen):
        for pipe in self.pipes:
            pygame.draw.rect(screen,(0,255,0),pipe)
