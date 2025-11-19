from bird import Bird
from pipe import PipeManager
from dqn import Agent
from env import FlappyEnv
import pygame
import sys
import os

pygame.init()

WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird - AI Playing")
clock = pygame.time.Clock()

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

bird = Bird(100, 300, "bird.png", 30, 30)
pipe_manager = PipeManager(WIDTH, HEIGHT, "pipe_top.png", "pipe_bottom.png")
env = FlappyEnv(bird, pipe_manager, WIDTH, HEIGHT)
agent = Agent()

# Load the trained model
if os.path.exists("flappy_model.pth"):
    agent.load("flappy_model.pth")
    agent.epsilon = 0  # No exploration, only exploitation
    print("Loaded trained model: flappy_model.pth")
else:
    print("No trained model found! Train first with: python train.py")
    sys.exit()

font = pygame.font.SysFont(None, 30)

while True:
    state = env.reset()
    done = False
    score = 0

    while not done:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    # Restart on spacebar
                    done = True

        # AI chooses action
        action = agent.choose_action(state)
        next_state, reward, done = env.step(action)
        state = next_state

        if reward > 0.5:  # Passed a pipe
            score += 1

        # Render
        screen.fill(WHITE)
        bird.draw(screen)
        pipe_manager.draw(screen)

        score_text = font.render(f"Score: {score}", True, BLACK)
        ai_text = font.render("AI Playing", True, BLACK)
        screen.blit(score_text, (10, 10))
        screen.blit(ai_text, (10, 40))

        pygame.display.update()
        clock.tick(60)

    print(f"Game Over - Score: {score}")
