import pygame
import sys

pygame.init()

# размер окна
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Red Ball Movement")

# цвета
WHITE = (255, 255, 255)
RED = (255, 0, 0)

# параметры
radius = 25
x, y = WIDTH // 2, HEIGHT // 2
speed = 20

clock = pygame.time.Clock()

running = True
while running:
    screen.fill(WHITE)

    # рисуем шар
    pygame.draw.circle(screen, RED, (x, y), radius)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # читать кнопки
    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP] and y - radius - speed >= 0:
        y -= speed
    if keys[pygame.K_DOWN] and y + radius + speed <= HEIGHT:
        y += speed
    if keys[pygame.K_LEFT] and x - radius - speed >= 0:
        x -= speed
    if keys[pygame.K_RIGHT] and x + radius + speed <= WIDTH:
        x += speed

    # обновить экран
    
    pygame.display.flip()
    clock.tick(30)

pygame.quit()
sys.exit()
