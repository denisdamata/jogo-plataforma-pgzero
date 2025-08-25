# main.py

# Jogo de Plataforma - Processo de Seleção para Professores Kodland
# 24-08-2025
# Direção e edição: Denis da Mata
# Arquitetura e implementação: DeepSeek e ChatGPT
# Sprites da internet incluindo https://grafxkid.itch.io/.

import math
from pygame import Rect
from classes import Player, Enemy, Button

WIDTH, HEIGHT = 288, 208
TITLE = "Platform Adventure"
GRAVITY = 0.3
JUMP_STRENGTH = -7
PLAYER_SPEED = 2
MENU, PLAYING, GAME_OVER = 0, 1, 2
game_state = MENU
score = 0
mouse_pos = None

player = Player()
enemies = [Enemy(100, 160), Enemy(200, 130)]

platforms = [
    (0, HEIGHT - 50, WIDTH, 25),
    (80, 90, 60, 10),
    (160, 60, 60, 10)
]
buttons = [
    Button(84, 80, "Start Game"),
    Button(84, 110, "Sound: On"),
    Button(84, 140, "Exit")
]

shadow1x1 = (1, 1) # Sombra 1 pixel pra baixo e 1 pixel pra direita
red_color = (255, 0, 0)
black_color = (0, 0, 0)

def draw():
    screen.clear()
    screen.blit("background", (0, 0))

    if game_state == MENU:
        screen.draw.text(TITLE, center=(WIDTH/2, 40), fontsize=32, color=(255, 215, 0), shadow = shadow1x1, scolor=red_color)
        for button in buttons:
            button.draw(screen, mouse_pos and button.rect.collidepoint(mouse_pos))
    elif game_state == PLAYING:
        ground = Actor('ground')
        ground.x = WIDTH / 2
        ground.y = HEIGHT - 25
        ground.draw()

        for plat in platforms[1:]:
            platform_actor = Actor("platform")
            platform_actor.x = plat[0] + plat[2]/2
            platform_actor.y = plat[1] + plat[3]/2
            platform_actor.draw()

        player.draw()
        for enemy in enemies:
            enemy.draw()
        screen.draw.text(f"Score: {score}", (10, 10), fontsize=14, shadow=shadow1x1, scolor=black_color)
    elif game_state == GAME_OVER:
        screen.draw.text("GAME OVER", center=(WIDTH/2, HEIGHT/2 - 30), fontsize=24, color=red_color, shadow=shadow1x1, scolor=black_color)
        screen.draw.text(f"Score: {score}", center=(WIDTH/2, HEIGHT/2 ), fontsize=20, shadow=shadow1x1, scolor=black_color)
        screen.draw.text("Click to restart", center=(WIDTH/2, HEIGHT/2 + 20), fontsize=18, shadow=shadow1x1, scolor=black_color)

def update():
    global game_state
    if game_state == PLAYING:
        if not player.update(platforms, GRAVITY, HEIGHT, PLAYER_SPEED, keyboard):
            game_state = GAME_OVER
        for enemy in enemies:
            enemy.update()
            enemy_rect = Rect(enemy.x, enemy.y, enemy.width, enemy.height)
            player_rect = Rect(player.x, player.y, player.width, player.height)
            if player_rect.colliderect(enemy_rect):
                game_state = GAME_OVER

def on_mouse_move(pos):
    global mouse_pos
    mouse_pos = pos

def on_mouse_down(pos):
    global game_state, player, enemies, score
    if game_state == MENU:
        if buttons[0].check_click(pos):
            game_state, score = PLAYING, 0
            player, enemies = Player(), [Enemy(100, 110), Enemy(200, 30)]
        elif buttons[2].check_click(pos):
            exit()
    elif game_state == GAME_OVER:
        game_state = MENU

def on_key_down(key):
    if game_state == PLAYING and (key == keys.UP or key == keys.SPACE):
        player.jump(JUMP_STRENGTH)
