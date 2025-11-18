import pygame 

class Bird:
    def __init__(self,x,y,image_path,width,height):
        self.original_image = pygame.image.load(image_path).convert_alpha()

        self.image = pygame.transform.scale(self.original_image, (width,height))
        self.rect = pygame.Rect(x,y,30,30)
        self.movement = 0 
        self.gravity = 0.5

    def jump(self):
        self.movement = -10

    def update(self):
        self.movement += self.gravity 
        self.rect.y += int(self.movement)

    def draw(self,screen):
        screen.blit(self.image,self.rect)

#        pygame.draw.rect(screen, (0, 0, 255), self.rect)  # Blue
