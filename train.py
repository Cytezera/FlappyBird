from bird import Bird
from pipe import PipeManager
from dqn import Agent
from env import FlappyEnv
import pygame
import sys

pygame.init()

# Create proper display window
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird - AI Training")
clock = pygame.time.Clock()

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)

bird = Bird(100, 300, "bird.png", 30, 30)
pipe_manager = PipeManager(WIDTH, HEIGHT, "pipe_top.png", "pipe_bottom.png")
env = FlappyEnv(bird, pipe_manager, WIDTH, HEIGHT)
agent = Agent()

font = pygame.font.SysFont(None, 30)
small_font = pygame.font.SysFont(None, 20)

episodes = 1000
for episode in range(episodes):
    state = env.reset()
    done = False
    total_reward = 0
    step_count = 0

    while not done:
        # Handle pygame events to prevent freezing
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        action = agent.choose_action(state)
        next_state, reward, done = env.step(action)
        agent.memory.add((state, action, reward, next_state, done))
        agent.train_step(batch_size=64)
        state = next_state
        total_reward += reward
        step_count += 1

        # Render the game
        screen.fill(WHITE)
        bird.draw(screen)
        pipe_manager.draw(screen)

        # Display training info
        episode_text = font.render(f"Episode: {episode + 1}/{episodes}", True, BLACK)
        reward_text = font.render(f"Reward: {total_reward:.1f}", True, BLACK)
        epsilon_text = small_font.render(f"Epsilon: {agent.epsilon:.3f}", True, BLACK)
        steps_text = small_font.render(f"Steps: {step_count}", True, BLACK)

        screen.blit(episode_text, (10, 10))
        screen.blit(reward_text, (10, 40))
        screen.blit(epsilon_text, (10, 70))
        screen.blit(steps_text, (10, 90))

        pygame.display.update()
        clock.tick(60)  # Run at 60 FPS

    agent.epsilon = max(agent.epsilon_min, agent.epsilon * agent.epsilon_decay)
    print(f"Episode {episode + 1}/{episodes} - Total Reward: {total_reward:.2f} - Steps: {step_count} - Epsilon: {agent.epsilon:.3f}")

# Save the trained model
agent.save("flappy_model.pth")
print("\nTraining complete! Model saved to: flappy_model.pth")

