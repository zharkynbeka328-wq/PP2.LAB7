import pygame, sys, math, datetime

pygame.init()
screen = pygame.display.set_mode((500, 500))
pygame.display.set_caption("Mickey Clock")

clock = pygame.time.Clock()
center = (250, 250)

# фон 
background = pygame.image.load("mickey_face.png").convert()
background = pygame.transform.scale(background, (500, 500))

# руки
hand_right = pygame.image.load("right_hand.jpeg").convert()  # минуты
hand_right.set_colorkey((255, 255, 255))  # убирает белый фон рук

hand_left = pygame.image.load("left_hand.jpeg").convert()   # секунды
hand_left.set_colorkey((255, 255, 255))  # убирает белый фон рук

# Середина остается неизменяемым, даже если крутится 
def blit_rotate_center(surf, image, center, angle):
    rotated = pygame.transform.rotate(image, angle)
    rect = rotated.get_rect(center=center)
    surf.blit(rotated, rect.topleft)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    screen.blit(background, (0, 0))

    # время
    now = datetime.datetime.now()
    minute_angle = -6 * now.minute     # каждая минута 6°
    second_angle = -6 * now.second     # каждая секунда 6°

    # чтобы руки крутились
    blit_rotate_center(screen, hand_right, center, minute_angle)
    blit_rotate_center(screen, hand_left, center, second_angle)

    pygame.display.flip()
    clock.tick(30)
