import pygame
import pygame_menu
from random import randint

pygame.init()

#окно меню
background=pygame.image.load("images/background1.jpg")
WIDTH, HEIGHT = 800, 600
FPS = 60

# cоздание окна
window = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
pygame.display.set_caption('butterFLY')

font1 = pygame.font.Font(None, 35)
font2 = pygame.font.Font(None, 80)

# изображения
imgfon = pygame.image.load('images/background.png')
imgfly = pygame.image.load('images/butterfly.png')
imgpu = pygame.image.load('images/pipeup1.png')
imgpd = pygame.image.load('images/pipedown1.png')

def start_the_game():
    py, sy, ay = HEIGHT // 2, 0, 0

    pipes = []
    pipesscores = []

    pipespeed = 3
    #размер прохода
    pipedist = 200
    pipepos = HEIGHT // 2
    timer = 10
    state = 'start'
    # персонаж
    player = pygame.Rect(WIDTH // 3, py, 56, 50)
    # жизни и очки
    lives = 3
    scores = 0

    play = True
    while play:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                play = False

        # управление: правая кнопки мыши и пробел
        press = pygame.mouse.get_pressed()
        keys = pygame.key.get_pressed()
        click = press[0] or keys[pygame.K_SPACE]

        if timer > 0:
            timer -= 1

        for i in range(len(pipes) - 1, -1, -1):
            pipe = pipes[i]
            pipe.x -= pipespeed

            # удаление труб с экрана и из памяти
            if pipe.right < 0:
                pipes.remove(pipe)
                if pipe in pipesscores:
                    pipesscores.remove(pipe)

        # состояния
        if state == 'start':
            if click and timer == 0 and len(pipes) == 0:
                state = 'play'
            py += (HEIGHT // 2 - py) * 0.1
            player.y = py
        elif state == 'play':
            if click:
                ay = -2
            else:
                ay = 0

            # скорость, ускорение
            py += sy - 2
            sy = (sy + ay + 1) * 0.98
            player.y = py

            # добавление труб и перемещение
            if len(pipes) == 0 or pipes[len(pipes) - 1].x < WIDTH - 200:
                pipes.append(pygame.Rect(WIDTH, 0, 50, pipepos - pipedist // 2))
                pipes.append(pygame.Rect(WIDTH, pipepos + pipedist // 2, 50, HEIGHT - pipepos + pipedist // 2))
                pipepos += randint(-100, 100)
                if pipepos < pipedist:
                    pipepos = pipedist
                elif pipepos > HEIGHT - pipedist:
                    pipepos = HEIGHT - pipedist

            # столкновение с границами экрана
            if player.top < 0 or player.bottom > HEIGHT:
                state = 'fall'

            # cтокновение с трубами
            for pipe in pipes:
                if player.colliderect(pipe):
                    state = 'fall'

                # счет очков
                if pipe.right < player.left and pipe not in pipesscores:
                    pipesscores.append(pipe)
                    scores += 5
                    # увеличение скорости движения труб через каждые 50 очков
                    pipespeed = 3 + scores // 50

        elif state == 'fall':
            sy, ay = 0, 0
            pipepos = HEIGHT // 2
            lives -= 1
            if lives > 0:
                state = 'start'
                timer = 60
            else:
                state = 'game over'
                timer = 180

        else:
            py += sy - 2
            sy = (sy + ay + 1) * 0.98
            player.y = py

            if timer == 0:
                play = False

        window.blit(imgfon, (0, 0))

        # вывод труб
        for pipe in pipes:
            if pipe.y == 0:
                rect = imgpu.get_rect(bottomleft=pipe.bottomleft)
                window.blit(imgpu, rect)
            else:
                rect = imgpd.get_rect(topleft=pipe.topleft)
                window.blit(imgpd, rect)

        image = imgfly.subsurface(0, 0, 56, 50)
        # вращение изображения
        image = pygame.transform.rotate(image, -sy * 2)
        window.blit(image, player)

        # вывод очков и жизней
        text = font1.render('Очки:' + str(scores), 0, pygame.Color('black'))
        window.blit(text, (10, 10))

        text = font1.render('Жизни:' + str(lives), 0, pygame.Color('black'))
        window.blit(text, (10, HEIGHT - 30))

        pygame.display.update()
        clock.tick(FPS)

pygame.draw.rect(window, (128, 128, 128), pygame.Rect(600, 730, 125, 125))
main_theme=pygame_menu.themes.THEME_DARK.copy()
main_theme.set_background_color_opacity(0.4)
menu = pygame_menu.Menu("Добро пожаловать :)", 600, 300,
                   theme=main_theme)
menu.add.text_input('Ваше имя: ', default=' ')
menu.add.button('Играть', start_the_game)

menu.add.button('Выход', pygame_menu.events.EXIT)
while True:

    window.blit(background,(0, 0))

    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            exit()

    if menu.is_enabled():
        menu.update(events)
        menu.draw(window)

    pygame.display.update()
