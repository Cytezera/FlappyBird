import pygame
class FlappyEnv:
    def __init__(self, bird, pipe_manager, width, height):
        self.bird = bird
        self.pipe_manager = pipe_manager
        self.width = width
        self.height = height

    def reset(self):
        self.bird.rect.center = (100, self.height // 2)
        self.bird.movement = 0
        self.pipe_manager.pipes.clear()
        return self.get_state()

    def step(self, action):
        # action: 0 = do nothing, 1 = jump
        if action == 1:
            self.bird.jump()

        self.bird.update()
        self.pipe_manager.move()

        reward = 0.1  # small reward for staying alive
        done = False

        # check if passed a pipe
        for pipe in self.pipe_manager.pipes:
            if pipe["rect"].right < self.bird.rect.left and not pipe["passed"]:
                reward += 1
                pipe["passed"] = True

        # check collision
        if self.bird.rect.top <= 0 or self.bird.rect.bottom >= self.height:
            done = True
            reward = -10
        for pipe in self.pipe_manager.pipes:
            if self.bird.rect.colliderect(pipe["rect"]):
                done = True
                reward = -10

        # spawn pipes occasionally
        if len(self.pipe_manager.pipes) == 0 or self.pipe_manager.pipes[-1]["rect"].x < self.width - 200:
            self.pipe_manager.spawn()

        next_state = self.get_state()
        return next_state, reward, done

    def get_state(self):
        # get nearest pipe
        pipes = [p for p in self.pipe_manager.pipes if p["rect"].x + p["rect"].width > self.bird.rect.x]
        if len(pipes) == 0:
            next_pipe = {"rect": pygame.Rect(self.width, 0, 80, 0), "type": "top", "passed": False}
        else:
            next_pipe = pipes[0]

        state = [
            self.bird.rect.y,
            self.bird.movement,
            next_pipe["rect"].x - self.bird.rect.x,
            next_pipe["rect"].height,
        ]
        return state

