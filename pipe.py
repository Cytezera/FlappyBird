import pygame 
import random 

PIPE_WIDTH = 80 
PIPE_GAP = 150 
PIPE_SPEED = 3 

class PipeManager:
    def __init__(self, screen_width, screen_height, top_image_path, bottom_image_path):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.bottom_image = pygame.image.load(bottom_image_path).convert_alpha()
        self.top_image = pygame.image.load(top_image_path).convert_alpha()

        self.pipes = [] 

    def create_pipe(self):
        height = random.randint(150,self.screen_height - 150)
        
        top_rect = pygame.Rect(self.screen_width,0,PIPE_WIDTH,height - PIPE_GAP // 2 )

        bottom_rect = pygame.Rect(self.screen_width,height + PIPE_GAP // 2 , PIPE_WIDTH , self.screen_height - height - PIPE_GAP // 2 )


        return(
                {"rect": top_rect, "type": "top" , "passed": False },
                {"rect": bottom_rect , "type": "bottom" , "passed": False }
        )

    def spawn(self):
        self.pipes.extend(self.create_pipe())

    def move(self):
        for pipe in self.pipes:
            pipe["rect"].x -= PIPE_SPEED

        self.pipes = [ pipe for pipe in self.pipes if pipe["rect"].right > 0 ]

    def draw(self,screen):
        for pipe in self.pipes:
            rect = pipe["rect"]
            
            if pipe["type"] == "top":
                img = pygame.transform.scale(self.top_image, (rect.width, rect.height))
            else :
                img = pygame.transform.scale(self.bottom_image, (rect.width, rect.height))
            screen.blit(img, rect.topleft)

