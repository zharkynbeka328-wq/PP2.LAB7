import pygame
import sys
import os

# Инициализация
pygame.init()
pygame.mixer.init()

# открыть экран
screen = pygame.display.set_mode((400, 200))
pygame.display.set_caption("🎵 Music Player")
font = pygame.font.SysFont(None, 40)

# список песен
music_folder = "music"
playlist = [os.path.join(music_folder, f) for f in os.listdir(music_folder) if f.endswith(".mp3")]

if not playlist:
    print("⚠️ 'music' папкасына кем дегенде бір .mp3 файл қосыңыз!")
    sys.exit()

current_index = 0
pygame.mixer.music.load(playlist[current_index])

# основной цикл
running = True
while running:
    screen.fill((240, 240, 240))
    text = font.render(f"Now Playing: {os.path.basename(playlist[current_index])}", True, (0, 0, 0))
    screen.blit(text, (20, 80))
    pygame.display.flip()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # управление
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_p:  # Play
                pygame.mixer.music.play()
            elif event.key == pygame.K_s:  # Stop
                pygame.mixer.music.stop()
            elif event.key == pygame.K_n:  # Next
                current_index = (current_index + 1) % len(playlist)
                pygame.mixer.music.load(playlist[current_index])
                pygame.mixer.music.play()
            elif event.key == pygame.K_b:  # Previous (Back)
                current_index = (current_index - 1) % len(playlist)
                pygame.mixer.music.load(playlist[current_index])
                pygame.mixer.music.play()

pygame.quit()
 