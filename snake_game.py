import pygame
import random

pygame.mixer.init()
eat_sound = pygame.mixer.Sound("assets/eat.wav")
game_over_sound = pygame.mixer.Sound("assets/game_over.wav")

class SnakeGame:
    def __init__(self):
        pygame.init()
        self.w, self.h = 640, 480
        self.win = pygame.display.set_mode((self.w, self.h))
        pygame.display.set_caption("Hand Gesture Snake")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("comicsans", 30)
        self.reset()

    def reset(self):
        self.snake = [(100, 100)]
        self.direction = "RIGHT"
        self.next_direction = "RIGHT"
        self.food = self.spawn_food()
        self.score = 0
        self.game_over = False
        self.speed = 2

    def spawn_food(self):
        return (random.randrange(0, self.w, 20), random.randrange(0, self.h, 20))

    def move(self):
        if self.game_over:
            return

        if (self.direction == "UP" and self.next_direction != "DOWN") or \
           (self.direction == "DOWN" and self.next_direction != "UP") or \
           (self.direction == "LEFT" and self.next_direction != "RIGHT") or \
           (self.direction == "RIGHT" and self.next_direction != "LEFT"):
            self.direction = self.next_direction

        x, y = self.snake[0]
        if self.direction == "UP": y -= 20
        if self.direction == "DOWN": y += 20
        if self.direction == "LEFT": x -= 20
        if self.direction == "RIGHT": x += 20

        new_head = (x, y)
        self.snake.insert(0, new_head)

        if new_head == self.food:
            self.score += 1
            eat_sound.play()
            self.food = self.spawn_food()
            self.speed = min(20, 10 + self.score // 3)
        else:
            self.snake.pop()

        if (x < 0 or x >= self.w or y < 0 or y >= self.h) or (new_head in self.snake[1:]):
            self.game_over = True
            game_over_sound.play()

    def draw(self):
        self.win.fill((30, 30, 30))
        for part in self.snake:
            pygame.draw.rect(self.win, (0, 255, 0), (*part, 20, 20))
        pygame.draw.rect(self.win, (255, 0, 0), (*self.food, 20, 20))
        score_text = self.font.render(f"Score: {self.score}", True, (255, 255, 255))
        self.win.blit(score_text, (10, 10))
        if self.game_over:
            go_text = self.font.render("GAME OVER! Press R to Restart", True, (255, 0, 0))
            self.win.blit(go_text, (self.w // 2 - go_text.get_width() // 2, self.h // 2 - 20))
        pygame.display.update()
