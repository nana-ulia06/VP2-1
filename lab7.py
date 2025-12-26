import pygame
import random

pygame.init()

width, height = 800, 600
white = (255, 255, 255)
black = (0, 0, 0)
fps = 60

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Собери как можно больше денег!")

player_image = pygame.image.load("player.png")
coin_image = pygame.image.load("coin.png")
player_rect = player_image.get_rect()

player_image = pygame.transform.scale(player_image, (200,200))
coin_image = pygame.transform.scale(coin_image, (50, 50))

# Звуковой эффект
coin_sound = pygame.mixer.Sound("coin_sound.mp3")

player_speed = 6
player_rect.x = width // 5
player_rect.y = height - 200

coins = []
score = 0

def spawn_coin():
    x = random.randint(0, width - coin_image.get_width())  # Используем ширину изображения монетки
    coin_rect = coin_image.get_rect(topleft=(x, 0))
    coins.append(coin_rect)

running = True
clock = pygame.time.Clock()
while running:
    screen.fill(white)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    mouse_x, mouse_y = pygame.mouse.get_pos()
    player_rect.center = (mouse_x, height)

    if random.randint(1, 20) == 1:  # 5% шанс появления монетки
        spawn_coin()

    for coin in coins[:]:
        coin.y += 10  # Скорость падения
        if coin.colliderect(player_rect):
            coins.remove(coin)
            score += 1
            coin_sound.play()
        if coin.y > height:
            coins.remove(coin)

    screen.blit(player_image, player_rect)
    for coin in coins:
        screen.blit(coin_image, coin)

    font = pygame.font.Font(None, 36)
    score_text = font.render(f'Счет: {score}', True, black)
    screen.blit(score_text, (10, 10))

    pygame.display.flip()
    clock.tick(fps)
