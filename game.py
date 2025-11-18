import pygame 
import sys 
from bird import Bird
from pipe import PipeManager

pygame.init()

WIDTH, HEIGHT = 400,600
screen = pygame.display.set_mode((WIDTH,HEIGHT))
clock = pygame.time.Clock()
FPS = 60 

WHITE = (255,255,255)

bird = Bird(100,HEIGHT // 2 , "bird.png", 30 , 30)

pipe_manager = PipeManager(WIDTH, HEIGHT, "pipe_top.png","pipe_bottom.png" )
SPAWNPIPE = pygame.USEREVENT
pygame.time.set_timer(SPAWNPIPE, 1500)

game_active = True 
score = 0 

def check_collision(bird, pipes):
    for pipe in pipes:
        if bird.rect.colliderect(pipe["rect"]):
            return False 
    if bird.rect.top <= 0 or bird.rect.bottom >= HEIGHT:
        return False 
    return True 

font = pygame.font.SysFont(None, 40)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and game_active:
                bird.jump()
            if event.key == pygame.K_SPACE and not game_active:

                bird.rect.center = (100, HEIGHT // 2 )
                bird.movement = 0 
                pipe_manager.pipes.clear()
                score = 0 
                game_active = True 

        if event.type == SPAWNPIPE:
            pipe_manager.spawn()

    if game_active: 
        bird.update()
        pipe_manager.move()
        for pipe in pipe_manager.pipes:
            if pipe["rect"].right < bird.rect.left and not pipe["passed"]:
                score += 0.5
                pipe["passed"] = True 

        game_active = check_collision(bird, pipe_manager.pipes)

    screen.fill(WHITE)
    bird.draw(screen)
    pipe_manager.draw(screen)

    score_surface = font.render(f"score: {int(score)}", True, (0,0,0))
    screen.blit(score_surface, (10,10))

    pygame.display.update()
    clock.tick(FPS)



