from bird import Bird
from pipe import PipeManager
from dqn import Agent
from env import FlappyEnv
import pygame 

pygame.init()
pygame.display.set_mode((1,1))
bird = Bird(100, 300, "bird.png", 30, 30)
pipe_manager = PipeManager(400, 600, "pipe_top.png", "pipe_bottom.png")
env = FlappyEnv(bird, pipe_manager, 400, 600)
agent = Agent()

episodes = 1000
for episode in range(episodes):
    state = env.reset()
    done = False
    total_reward = 0
    while not done:
        action = agent.choose_action(state)
        next_state, reward, done = env.step(action)
        agent.memory.add((state, action, reward, next_state, done))
        agent.train_step(batch_size=64)
        state = next_state
        total_reward += reward
    agent.epsilon = max(agent.epsilon_min, agent.epsilon*agent.epsilon_decay)
    print(f"Episode {episode} Total Reward: {total_reward}")

