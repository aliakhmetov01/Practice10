import pygame
import random
import sys
import time
from pygame.locals import *

pygame.init()

WIDTH, HEIGHT = 600, 400
BLOCK_SIZE = 20
FPS = 10
BLUE = (128, 166, 255)
WHITE = (255, 255, 255)
RED   = (255, 0, 0)
GREEN = (0, 255, 0)
font = pygame.font.SysFont("Verdana", 60)
game_over = font.render("Game Over", True, "BLACK")

class Snake:
    def __init__(self):
        self.body = [[100, 100], [80, 100], [60, 100]]
        self.direction = "RIGHT"

    def move(self):
        x, y = self.body[0]
        if self.direction == "UP":    y -= BLOCK_SIZE
        if self.direction == "DOWN":  y += BLOCK_SIZE
        if self.direction == "LEFT":  x -= BLOCK_SIZE
        if self.direction == "RIGHT": x += BLOCK_SIZE
        
        self.body.insert(0, [x, y])

    def draw(self, surface):
        for segment in self.body:
            pygame.draw.rect(surface, GREEN, [segment[0], segment[1], BLOCK_SIZE, BLOCK_SIZE])

class Food:
    def __init__(self):
        self.spawn()

    def spawn(self):
        self.x = random.randint(0, (WIDTH - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE
        self.y = random.randint(0, (HEIGHT - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE

    def draw(self, surface):
        pygame.draw.rect(surface, RED, [self.x, self.y, BLOCK_SIZE, BLOCK_SIZE])

screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

snake = Snake()
food = Food()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and snake.direction != "DOWN":
                snake.direction = "UP"
            elif event.key == pygame.K_DOWN and snake.direction != "UP":
                snake.direction = "DOWN"
            elif event.key == pygame.K_LEFT and snake.direction != "RIGHT":
                snake.direction = "LEFT"
            elif event.key == pygame.K_RIGHT and snake.direction != "LEFT":
                snake.direction = "RIGHT"

    snake.move()

    if snake.body[0][0] == food.x and snake.body[0][1] == food.y:
        food.spawn()
        FPS += 1
    else:
        snake.body.pop()

    head_x, head_y = snake.body[0]
    if head_x < 0 or head_x >= WIDTH or head_y < 0 or head_y >= HEIGHT:
        screen.fill(RED)
        screen.blit(game_over, (WIDTH // 2 - 170, HEIGHT // 2 - 50))
        pygame.display.flip()
        time.sleep(2)
        pygame.quit()
        sys.exit()

    screen.fill(BLUE)
    snake.draw(screen)
    food.draw(screen)

    speed_font = pygame.font.SysFont("Verdana", 20)
    speed_txt = speed_font.render(f"Speed: {FPS}", True, WHITE)
    screen.blit(speed_txt, (10, 10))
    
    pygame.display.flip()
    clock.tick(FPS)
