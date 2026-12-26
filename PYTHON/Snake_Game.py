
import pygame
import random

pygame.init()

# Screen
screen = pygame.display.set_mode((600, 600))
pygame.display.set_caption("My Snake Game")

clock = pygame.time.Clock()

# Colors
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)


# Snake Class
class Snake:

    def __init__(self):
        self.x = 100
        self.y = 100
        self.size = 20
        self.speed = 20

    def move(self, direction):
        if direction == "UP":
            self.y -= self.speed

        elif direction == "DOWN":
            self.y += self.speed

        elif direction == "LEFT":
            self.x -= self.speed

        elif direction == "RIGHT":
            self.x += self.speed

    def draw(self):
        pygame.draw.rect(
            screen, GREEN,
            (self.x, self.y, self.size, self.size)
        )


# Food Class
class Food:

    def __init__(self):
        self.x = random.randrange(0, 580, 20)
        self.y = random.randrange(0, 380, 20)

    def draw(self):
        pygame.draw.rect(
            screen, RED,
            (self.x, self.y, 20, 20)
        )

    def new_food(self):
        self.x = random.randrange(0, 580, 20)
        self.y = random.randrange(0, 380, 20)


# Game Class
class Game:

    def __init__(self):
        self.snake = Snake()
        self.food = Food()
        self.direction = "RIGHT"
        self.score = 0
        self.running = True

    def handle_events(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_UP:
                    self.direction = "UP"

                elif event.key == pygame.K_DOWN:
                    self.direction = "DOWN"

                elif event.key == pygame.K_LEFT:
                    self.direction = "LEFT"

                elif event.key == pygame.K_RIGHT:
                    self.direction = "RIGHT"

    def update(self):

        self.snake.move(self.direction)

        # Food collision
        if (self.snake.x == self.food.x and
                self.snake.y == self.food.y):

            self.score += 1
            self.food.new_food()

    def draw(self):

        screen.fill(BLACK)

        self.snake.draw()
        self.food.draw()

        font = pygame.font.SysFont(None, 30)

        text = font.render(
            "Score: " + str(self.score), True, WHITE
        )

        screen.blit(text, (10, 10))

        pygame.display.update()

    def check_game_over(self):

        if (self.snake.x < 0 or self.snake.x >= 600 or
                self.snake.y < 0 or self.snake.y >= 400):

            self.running = False

    def run(self):

        while self.running:

            self.handle_events()
            self.update()
            self.check_game_over()
            self.draw()

            clock.tick(5)

        pygame.quit()


# Main Program
game = Game()
game.run()
