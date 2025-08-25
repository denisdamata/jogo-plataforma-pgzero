# classes.py

from pgzero.actor import Actor
from pygame import Rect

class Player:
    def __init__(self):
        self.x, self.y = 50, 100
        self.actor = Actor('player_idle1_r')
        self.width, self.height = self.actor.width, self.actor.height
        self.velocity_x = self.velocity_y = 0
        self.direction = 1
        self.animation_frame = 0
        self.state = "idle"
        self.on_ground = False

    def update(self, platforms, gravity, height, player_speed, keyboard):
        self.velocity_y += gravity
        self.x += self.velocity_x
        self.y += self.velocity_y

        player_rect = Rect(self.x, self.y, self.width, self.height)

        for plat in platforms:
            plat_rect = Rect(plat[0], plat[1], plat[2], plat[3])
            if player_rect.colliderect(plat_rect):
                if self.velocity_y >= 0 and player_rect.bottom <= plat_rect.bottom:
                    self.y = plat[1] - self.height
                    self.velocity_y = 0
                    self.on_ground = True

        self.velocity_x = 0
        if keyboard.left:
            self.velocity_x = -player_speed
            self.direction = -1
        if keyboard.right:
            self.velocity_x = player_speed
            self.direction = 1

        if self.y > height:
            return False

        self.animation_frame += 0.1

        if not self.on_ground:
            self.state = "jumping"
        elif self.velocity_x != 0:
            self.state = "running"
        else:
            self.state = "idle"

        return True

    def jump(self, jump_strength):
        if self.on_ground:
            self.velocity_y = jump_strength

    def draw(self):
        frame = int(self.animation_frame) % 4 + 1
        side = 'l' if self.direction == -1 else 'r'
        sprite_name = f"player_{self.state}{frame}_{side}"
        self.actor = Actor(sprite_name)
        self.actor.x = self.x + self.width/2
        self.actor.y = self.y + self.height/2
        self.actor.draw()
        self.width, self.height = self.actor.width, self.actor.height

class Enemy:
    def __init__(self, x, y):
        self.x, self.y = x, y
        self.actor = Actor('enemy_walk1_r')
        self.width, self.height = self.actor.width, self.actor.height
        self.direction = 1
        self.speed = 1.0
        self.animation_frame = 0
        self.start_x = x
        self.patrol_distance = 40

    def update(self):
        self.x += self.speed * self.direction
        self.animation_frame += 0.1

        if abs(self.x - self.start_x) > self.patrol_distance:
            self.direction *= -1

    def draw(self):
        frame_idx = int(self.animation_frame) % 2 + 1
        side = 'l' if self.direction == -1 else 'r'
        sprite_name = f"enemy_walk{frame_idx}_{side}"
        self.actor = Actor(sprite_name)
        self.actor.x = self.x + self.width/2
        self.actor.y = self.y + self.height/2
        self.actor.draw()
        self.width, self.height = self.actor.width, self.actor.height

class Button:
    def __init__(self, x, y, text):
        self.rect = Rect(x, y, 120, 25)
        self.text = text

    def draw(self, screen_surface, hover=False):
        color = (150, 150, 255) if hover else (100, 100, 200)
        screen_surface.draw.filled_rect(self.rect, color)
        screen_surface.draw.text(self.text, center=self.rect.center, fontsize=16)

    def check_click(self, pos):
        return self.rect.collidepoint(pos)
